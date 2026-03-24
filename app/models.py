from orm.fields import CharField, IntField, ForeignKey
from orm.models import Model

class User(Model):
    name = CharField()
    address = CharField()
    number = IntField()

class Transaction(Model):
    sender = CharField()
    receiver = CharField()
    amount = IntField()

class Post(Model):
    title = CharField()
    author = ForeignKey(User)