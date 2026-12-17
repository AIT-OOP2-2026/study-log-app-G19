from datetime import date, timedelta
from flask import Blueprint, jsonify, request
from peewee import fn
from models import StudyLog

# 日毎の勉強時間グラフ用のAPI（JSONを返す）
daily_api_bp = Blueprint('daily_api', __name__, url_prefix='/api')


@daily_api_bp.route('/daily')
def daily():
    # /api/daily?user_id=1 → そのユーザーのみ、user_id なし → 全員の合計
    user_id = request.args.get('user_id', type=int)

    # 直近14日分の日付（記録のない日も0分で表示するため、先に全日分を作る）
    days = 14
    today = date.today()
    dates = [today - timedelta(days=i) for i in range(days - 1, -1, -1)]

    query = (StudyLog
             .select(StudyLog.study_date, fn.SUM(StudyLog.study_minutes).alias('total'))
             .where(StudyLog.study_date >= dates[0])
             .group_by(StudyLog.study_date))
    if user_id:
        query = query.where(StudyLog.user == user_id)

    totals = {str(row.study_date): row.total for row in query}

    return jsonify({
        'labels': [d.strftime('%m/%d') for d in dates],
        'minutes': [totals.get(d.isoformat(), 0) for d in dates],
    })



