from unicodedata import category

from tortoise import Tortoise, run_async
from catalog_product.models import Category, Product


async def init():
    await Tortoise.init(
        db_url="sqlite://catalog.db",
        modules={'models': ['catalog_product.models']}
    )

    await Tortoise.generate_schemas()


    # root = await Category.create(name = 'Корм')
    # sub_category = await Category.create(name = 'Для собак', parent = root)
    # sub_category_2 = await Category.create(name = 'Premium', parent = sub_category)
    # level = await sub_category_2.level_nesting()
    #
    # product = await Product.create(name = 'Proplan', category = sub_category_2, description = 'Для средних пород', price = 1000, level = level)
    # root = await Category.get(id=1)
    # sub_category = await Category.create(name = 'Для кошек', parent=root)
    categor = await Category.get(id = 4 )
    level = await categor.level_nesting()
    product = await Product.create(name='Purina', category = categor, description = 'Для всех пород', price = 1499, level=level)



    await Tortoise.close_connections()


run_async(init())