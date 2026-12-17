from flask import Flask, render_template, jsonify
from peewee import JOIN, fn
from models import initialize_database, User, StudyLog  # ← User を追加
from routes import blueprints

app = Flask(__name__)

# データベースの初期化
initialize_database()

# 各Blueprintをアプリケーションに登録
for blueprint in blueprints:
    app.register_blueprint(blueprint)

# ホームページのルート
@app.route('/')
def index():
    users = User.select()  # ← ユーザー一覧を取得
    return render_template('index.html', users=users)  # ← テンプレートに渡す

# 勉強時間ランキングAPI
@app.route('/api/ranking')
def ranking():
    # ユーザーごとの勉強時間の合計
    total_minutes = fn.COALESCE(
        fn.SUM(StudyLog.study_minutes), 0
    )

    # 勉強時間が多い順に並べる
    query = (
        User
        .select(
            User.id,
            User.name,
            total_minutes.alias('total_minutes')
        )
        .join(StudyLog, JOIN.LEFT_OUTER)
        .group_by(User.id, User.name)
        .order_by(total_minutes.desc())
    )

    rankings = []

    for user in query:
        rankings.append({
            'user_id': user.id,
            'name': user.name,
            'total_minutes': int(user.total_minutes)
        })

    return jsonify(rankings)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080, debug=True)