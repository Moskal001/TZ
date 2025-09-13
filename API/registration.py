import uvicorn
from fastapi import FastAPI, Security, Depends
from fastapi.security import APIKeyHeader
from tortoise.contrib.fastapi import register_tortoise
from users_database.user_model import User
from utils.utils import app


API_KEY_NAME =  'name'
API_KEY_EMAIL = 'e-mail'
API_KEY_PASSWORD = 'password'

api_key_name_header = APIKeyHeader(name=API_KEY_NAME, auto_error=True)
api_key_email_header = APIKeyHeader(name=API_KEY_EMAIL, auto_error=True)
api_key_password_header = APIKeyHeader(name=API_KEY_PASSWORD, auto_error=True)



def get_data_new_user(name: str = Security(api_key_name_header),
                      email: str = Security(api_key_email_header),
                      password: str = Security(api_key_password_header)):

    return name, email, password

@app.get('/registration/')
async def registration(data: str = Depends(get_data_new_user)):
    name, email, password = data
    if User.get(email=email):
        return {'message': f'Пользователь с данным {email} уже зарегистрирован'}

    await User.create(name=name, email=email, password=password)

    return {'message': f'{name}, Вы успешно зарегистрированы.'}

# register_tortoise(app=app,
#                   db_url="sqlite:///home/moskal001/PycharmProjects/TZ/catalog_product/catalog.db",
#                   modules={'models': ['users_database.user_model']},
#                   generate_schemas=True,
#                   add_exception_handlers=True)


