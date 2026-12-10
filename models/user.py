from peewee import Model, CharField, IntegerField
from .db import db

class User(Model):
    name = CharField()              # 名前
    grade = IntegerField()          # 学年
    goal_minutes = IntegerField()   # 1日の目標勉強時間（分）

    class Meta:
        database = db