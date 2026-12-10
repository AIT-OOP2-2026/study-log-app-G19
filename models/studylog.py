from peewee import Model, ForeignKeyField, DateTimeField
from .db import db
from .user import User
from .subject import Subject

class StudyLog(Model):
    user = ForeignKeyField(User, backref='studylogs')
    subject = ForeignKeyField(Subject, backref='studylogs')
    studylog_date = DateTimeField()

    class Meta:
        database = db
