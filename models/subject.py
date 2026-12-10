from peewee import Model, CharField
from .db import db

class Subject(Model):
    name = CharField()
    field = CharField()

    class Meta:
        database = db
