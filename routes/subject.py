from flask import Blueprint, render_template, request, redirect, url_for
from models import Subject

# Blueprintの作成
subject_bp = Blueprint('subject', __name__, url_prefix='/subjects')

@subject_bp.route('/')
def list():
    subjects = Subject.select()
    return render_template('subject_list.html', title='製品一覧', items=subjects)


@subject_bp.route('/add', methods=['GET', 'POST'])
def add():
    
    # POSTで送られてきたデータは登録
    if request.method == 'POST':
        name = request.form['name']
        price = request.form['price']
        Subject.create(name=name, price=price)
        return redirect(url_for('subject.list'))
    
    return render_template('subject_add.html')


@subject_bp.route('/edit/<int:subject_id>', methods=['GET', 'POST'])
def edit(subject_id):
    subject_obj = Subject.get_or_none(Subject.id == subject_id)
    if not Subject:
        return redirect(url_for('subject.list'))

    if request.method == 'POST':
        Subject.name = request.form['name']
        Subject.price = request.form['price']
        Subject.save()
        return redirect(url_for('subject.list'))

    return render_template('subject_edit.html', subject=Subject)
