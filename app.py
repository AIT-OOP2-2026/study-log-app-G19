from flask import Flask, render_template
from models import initialize_database, User  # ← User を追加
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

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080, debug=True)