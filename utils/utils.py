from fastapi import FastAPI
from tortoise.contrib.fastapi import RegisterTortoise

app = FastAPI()

# register_db = RegisterTortoise(app,
#                 db_url="sqlite:///home/moskal001/PycharmProjects/TZ/catalog_product/catalog.db",
#                 modules={'models': ['catalog_product.models',
#                                     'users_database.user_model']},
#                 generate_schemas=True,
#                 add_exception_handlers=True)
