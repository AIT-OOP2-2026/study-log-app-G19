from peewee import Model, ForeignKeyField, DateTimeField
from .db import db
from .user import User
from .subject import subject

class StudyLog(Model):
    user = ForeignKeyField(User, backref='studylogs')
    subject = ForeignKeyField(subject, backref='studylogs')
    studylog_date = DateTimeField()

    class Meta:
        database = db
