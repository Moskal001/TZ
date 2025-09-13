from fastapi import FastAPI
import uvicorn
from tortoise.contrib.fastapi import register_tortoise
from catalog_product.models import Product, Category
from utils.utils import app



def find_parent(main_dict: dict, parent_name: str):
    result = {}
    if parent_name in list(main_dict.keys()):

        result = main_dict[parent_name]
        return result

    for key_dict in main_dict:
        sub_dict = main_dict[key_dict]
        result = find_parent(sub_dict, parent_name)

        if result:
            return result

    return result

# main_dict = {'a':{'b':{'c': {}}}, 'f': {'g': {'h': {'a'}}}}
# sub = find_parent(main_dict, 'g')
# print(sub)


async def catalog_json(catalog: list):
    catalog_dict = {}
    for category in catalog:
        if not category.parent_id:
            catalog_dict[category.name] = {}
        else:
            parent_id = category.parent_id

            parent = await Category.get(id=parent_id)

            sub_catalog = find_parent(catalog_dict, parent.name)
            sub_catalog[category.name] = {}

    return catalog_dict




@app.get("/catalog")
async def get_catalog():
    catalog = await Category.all()
    catalog = await catalog_json(catalog)
    return catalog



# if __name__ == '__main__':
#     register_tortoise(app,
#                       db_url="sqlite:///home/moskal001/PycharmProjects/TZ/catalog_product/catalog.db",
#                       modules={'models': ['catalog_product.models']},
#                       generate_schemas=True,
#                       add_exception_handlers=True)
#
#
#
#     uvicorn.run(app)
