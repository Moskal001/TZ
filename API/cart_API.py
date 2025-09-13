import jwt
import uvicorn
from fastapi import FastAPI, Header
from tortoise.contrib.fastapi import register_tortoise
from utils.utils import app
from catalog_product.models import Product
from users_database.user_model import User
from pydantic import BaseModel
from jwt import decode


class NewProduct(BaseModel):
    product_id: int
    count: int



@app.post('/add_cart/')
async def add_cart(new_product: NewProduct, authorization: str = Header(default=None)):
    product = await Product.get(id = new_product.product_id)



    if authorization:
        user_token = authorization[7:]
        data_user = jwt.decode(user_token, 'SECRET_KEY', 'HS256')

        user = await User.get(id = data_user['id'])
        user_cart = user.user_cart

        if not user_cart.get(product.name):
            user_cart[product.name] = new_product.count

        else:
            user_cart[product.name] += new_product.count


        await user.save()
        print(user.user_cart)

    return 'ok'

@app.get('/cart')
async def get_cart(authorization: str = Header(default=None)):
    if authorization is None:
        return "Вы не авторизовались."

    user_token = authorization[7:]
    user_data = jwt.decode(user_token, 'SECRET_KEY', 'HS256')
    user = await User.get(id = user_data['id'])

    user_cart = user.user_cart

    result_price = 0
    for name_product in user_cart:
        product = await Product.get(name = name_product)
        result_price += product.price * user_cart[name_product]

    return user_cart, f'Итого: {result_price} руб'



# register_tortoise(app=app,
#                   db_url="sqlite:///home/moskal001/PycharmProjects/TZ/catalog_product/catalog.db",
#                   modules={'models': ['users_database.user_model',
#                                       'catalog_product.models']},
#                   generate_schemas=True,
#                   add_exception_handlers=True)
#
# uvicorn.run(app)