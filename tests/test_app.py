from http import HTTPStatus

from fastapi.testclient import TestClient

from fast_zero.app import app


def test_root_deve_retornar_ok_e_ola_mundo():
    """
    Esse teste tem 3 etapas (AAA)
    - A: Arrange - Arranjo
    - A: Act - Executa a coisa (o SUT - System under test)
    - Assert - Garanta que A é A
    """

    # arrange
    client = TestClient(app)

    response = client.get('/')

    assert response.status_code == HTTPStatus.OK
    assert response.json() == {'message': 'Olá, mundo!'}


def test_hello_world_html():
    client = TestClient(app)

    response = client.get('/html_hello')

    assert response.status_code == HTTPStatus.OK

    expect_html = '<h1>Hello, World!</h1>'

    assert response.text == expect_html
