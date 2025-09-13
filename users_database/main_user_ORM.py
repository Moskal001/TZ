from tortoise import Tortoise, run_async
from users_database.user_model import User


async def init_user():
    await Tortoise.init(
        db_url='sqlite:///home/moskal001/PycharmProjects/TZ/catalog_product/catalog.db',
        modules={'models': ['users_database.user_model']}
    )



    await Tortoise.generate_schemas()

    # await User.create(name='Саша', email='aaa@mail.ru')
    await Tortoise.close_connections()


run_async(init_user())