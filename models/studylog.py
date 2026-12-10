from datetime import date
from peewee import Model, ForeignKeyField, IntegerField, DateField
from .db import db
from .user import User
from .subject import Subject

class StudyLog(Model):
    user = ForeignKeyField(User, backref='studylogs')
    subject = ForeignKeyField(Subject, backref='studylogs')
    study_minutes = IntegerField()             # 学習時間
    study_date = DateField(default=date.today) # 学習日

    class Meta:
        database = db