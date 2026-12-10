# アプリ名: study-log-app-G19

---
## メンバー・役割分担

| 役割 | 学籍番号 | GitHub ID | 担当機能（データ） | 主な担当ファイル |
| :--- | :--- | :--- | :--- | :--- |
| リーダー | k25147 | yumenon-alt | リポジトリ管理・全体設計・PRレビュー |`README.md`|
| メンバー | k25061 | almondchocola10-svg | ユーザー（User）の登録・一覧・編集 | `models/user.py`, `routes/user.py`, `templates/user_.html` |
| メンバー | k25141 | HikaYoko141 | 科目・タスク（Subject）の登録・一覧・編集 | `models/subject.py`, `routes/subject.py`, `templates/subject_.html` |
| メンバー | k25142 | 142Hikaru | 学習記録（StudyLog）の登録・一覧・編集 | `models/studylog.py`, `routes/studylog.py`, `templates/studylog_.html` |

### 開発ルール（全員共通）
* 作業前に `main` ブランチを最新化（Fetch / Pull）してから、自分用の作業ブランチ（例：`feature/user`）を作成して実装する。
* Pull Request を作成する際は、マージ先が必ず自分たちのグループリポジトリ（`AIT-OOP2-2026/study-log-app-G19` の `main`）になっていることを確認する。
概要:
ユーザーごとの日々の勉強・作業時間や取り組んだ科目を記録・管理できるWebアプリケーションです。
「誰が」「どの科目（分野）を」「いつ・何分学習したか」をデータベース（SQLite）に保存・編集でき、学習状況の振り返りや目標達成度の可視化（第11回実装予定）に活用できます。

### 登録データ構成
* **ユーザー（User）**: ID, 名前, 目標学習時間（分）
* **科目・タスク（Subject）**: ID, 科目名, 分野（プログラミング・数学・語学など）
* **学習記録（StudyLog）**: ID, ユーザーID, 科目ID, 学習時間（分）, 学習日

## アピールポイント

この部分に、発表に替わる内容を書きます。
アプリケーション動作のサンプル動画などを貼り付けられると良いです。
※動画の貼り付けは、GIFアニメーションなどでも可です。

## 動作条件: require

> 動作に必要な条件を書いてください。

```bash
python 3.14 or higher

# python lib
Flask==3.1.3
peewee==4.5.3
```

## 使い方: usage

> このリポジトリのアプリを動作させるために行う手順を詳細に書いてください。

```bash
$ python app.py
# Try accessing "http://localhost:8080" in your browser.
```
