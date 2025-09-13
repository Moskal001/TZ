from tortoise import Model, fields

class User(Model):
    id = fields.IntField(pk=True)
    name = fields.CharField(max_length=20)
    email = fields.CharField(max_length=40)
    user_cart = fields.JSONField(default=dict, null=True)
    password = fields.CharField(max_length=100, null=True)