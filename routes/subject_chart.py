from flask import Blueprint, jsonify, request
from peewee import fn
from models import StudyLog, Subject

# 科目ごとの学習時間の合計を返すAPI
subject_chart_bp = Blueprint('subject_chart', __name__, url_prefix='/api')


@subject_chart_bp.route('/subject-totals')
def subject_totals():
    # 科目ごとに学習時間を合計する
    query = (StudyLog
             .select(Subject.id.alias('subject_id'),
                     Subject.name.alias('subject_name'),
                     fn.SUM(StudyLog.study_minutes).alias('total'))
             .join(Subject)
             .group_by(Subject.id))

    # ユーザーが選ばれていたら、そのユーザーの記録だけにしぼる
    user_id = request.args.get('user_id', type=int)
    if user_id:
        query = query.where(StudyLog.user == user_id)

    rows = list(query.order_by(fn.SUM(StudyLog.study_minutes).desc()).dicts())

    # 全科目を追加された順（IDの順）に並べて、各科目が何番目かを調べる
    all_subject_ids = [s.id for s in Subject.select().order_by(Subject.id)]

    return jsonify({
        'labels': [row['subject_name'] for row in rows],
        'totals': [row['total'] for row in rows],
        'color_indexes': [all_subject_ids.index(row['subject_id']) for row in rows],
    })