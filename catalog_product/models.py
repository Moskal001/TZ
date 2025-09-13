from tortoise.models import Model
from tortoise import fields

class Category(Model):
    id = fields.IntField(pk=True)
    name = fields.CharField(max_length=20)
    parent = fields.ForeignKeyField('models.Category', related_name='sub_category', null=True)

    async def level_nesting(self, level=1):
        await self.fetch_related('parent')
        if self.parent is None:
            return level

        return await self.parent.level_nesting(level + 1)



class Product(Model):
    id = fields.IntField(pk=True)
    name = fields.CharField(max_length=20)
    description = fields.CharField(max_length=100)
    price = fields.IntField()
    category = fields.ForeignKeyField('models.Category', related_name='products')
    level = fields.IntField()






