from flask import Blueprint, render_template, request, redirect, url_for
from models import StudyLog, User, Subject

# Blueprintの作成
studylog_bp = Blueprint('studylog', __name__, url_prefix='/studylogs')

@studylog_bp.route('/')
def list():
    studylogs = StudyLog.select()
    return render_template('studylog_list.html', title='学習記録一覧', items=studylogs)


@studylog_bp.route('/add', methods=['GET', 'POST'])
def add():
    if request.method == 'POST':
        user_id = request.form['user_id']
        subject_id = request.form['subject_id']
        study_minutes = request.form['study_minutes']
        study_date = request.form['study_date']
        StudyLog.create(
            user=user_id,
            subject=subject_id,
            study_minutes=study_minutes,
            study_date=study_date,
        )
        return redirect(url_for('studylog.list'))

    users = User.select()
    subjects = Subject.select()
    return render_template('studylog_add.html', users=users, subjects=subjects)

@studylog_bp.route('/edit/<int:studylog_id>', methods=['GET', 'POST'])
def edit(studylog_id):
    log = StudyLog.get_or_none(StudyLog.id == studylog_id)
    if not log:
        return redirect(url_for('studylog.list'))

    if request.method == 'POST':
        log.user = request.form['user_id']
        log.subject = request.form['subject_id']
        log.study_minutes = request.form['study_minutes']
        log.study_date = request.form['study_date']
        log.save()
        return redirect(url_for('studylog.list'))

    users = User.select()
    subjects = Subject.select()
    return render_template('studylog_edit.html', studylog=log, users=users, subjects=subjects)

@studylog_bp.route('/delete/<int:studylog_id>', methods=['POST'])
def delete(studylog_id):
    log = StudyLog.get_or_none(StudyLog.id == studylog_id)
    if log:
        log.delete_instance()
    return redirect(url_for('studylog.list'))