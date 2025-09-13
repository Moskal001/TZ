import uvicorn
from fastapi import FastAPI
from catalog_product.models import Product
from pydantic import BaseModel, Field
from tortoise.contrib.fastapi import register_tortoise
from utils.utils import app



class GetProduct(BaseModel):
    product_category: int






@app.post('/product')
async def get_product(get: GetProduct):
    product_list = await Product.all()
    product_dict = {}
    for i_product in product_list:
        if get.product_category:
            if i_product.category_id == get.product_category:
                product_dict[i_product.name] = {'price': i_product.price, 'description': i_product.description}
        else:
            product_dict[i_product.name] = {'price': i_product.price, 'description': i_product.description}


    return product_dict








# register_tortoise(app,
#                 db_url="sqlite:///home/moskal001/PycharmProjects/TZ/catalog_product/catalog.db",
#                 modules={'models': ['catalog_product.models']},
#                 generate_schemas=True,
#                 add_exception_handlers=True)
#
# uvicorn.run(app)