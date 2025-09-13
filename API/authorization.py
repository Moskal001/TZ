import uvicorn
from fastapi import FastAPI, Depends, Security, responses
from users_database.user_model import User
from API.registration import api_key_password_header, api_key_email_header
from tortoise.contrib.fastapi import register_tortoise
from tortoise.exceptions import DoesNotExist
import jwt
from utils.utils import app




@app.get('/authorization/')
async def authorization(email: str = Security(api_key_email_header),
                       password: str = Security(api_key_password_header)):

    try:
        user = await User.get(email=email)
    except DoesNotExist:

        return {'message': f'Пользователь с e-mail {email} не зарегистрирован.'}

    if password != user.password:
        return  {'message': 'Пароль неверный.'}
    data_user = {'id': user.id, 'name': user.name}
    token = jwt.encode(data_user, 'SECRET_KEY', 'HS256')
    return {'message': f'{user.name}, Вы успешной авторизовались.',
            'user_token': token}




# register_tortoise(app=app,
#                   db_url="sqlite:///home/moskal001/PycharmProjects/TZ/catalog_product/catalog.db",
#                   modules={'models': ['users_database.user_model']},
#                   generate_schemas=True,
#                   add_exception_handlers=True)

