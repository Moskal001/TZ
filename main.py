import uvicorn

from API import API_catalog, API_product, authorization, cart_API, registration
from utils.utils import app
from tortoise.contrib.fastapi import register_tortoise


if __name__ == '__main__':

    register_tortoise(app=app,
                      db_url="sqlite:///home/moskal001/PycharmProjects/TZ/catalog_product/catalog.db",
                      modules={'models': ['users_database.user_model',
                                          'catalog_product.models']},
                      generate_schemas=True,
                      add_exception_handlers=True)

    uvicorn.run(app)