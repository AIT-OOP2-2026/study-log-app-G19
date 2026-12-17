from .user import user_bp
from .subject import subject_bp
from .studylog import studylog_bp
from .daily_api import daily_api_bp

# Blueprintをリストとしてまとめる
blueprints = [
  user_bp,
  subject_bp,
  studylog_bp,
  daily_api_bp
]
