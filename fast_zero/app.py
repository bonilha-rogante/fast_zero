from http import HTTPStatus

from fastapi import FastAPI
from fastapi.responses import HTMLResponse

from fast_zero.schemas import Message

app = FastAPI(title='Minha API')


@app.get('/', status_code=HTTPStatus.OK, response_model=Message)
def read_root():
    return {'message': 'Olá, mundo!'}


@app.get('/html_hello', status_code=HTTPStatus.OK, response_class=HTMLResponse)
def read_hello_html():
    return '<h1>Hello, World!</h1>'


# @app.get('/', status_code=HTTPStatus.OK, response_class=HTMLResponse)
# def read_root():
#     return '''
#         <html>
#             <head>
#                 <title> Nosso olá, mundo!</title>
#             </head>
#             <body>
#                 <h1>
#                     Olá, Mundo!
#                 </h1>
#             </body>
#         </html>
#         '''
