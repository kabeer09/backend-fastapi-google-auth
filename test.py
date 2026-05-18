from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_register():

    response = client.post(
        "/register",
        json={
            "email": "test@gmail.com",
            "password": "1234"
        }
    )

    assert response.status_code == 200


def test_login():

    response = client.post(
        "/login",
        json={
            "email": "test@gmail.com",
            "password": "1234"
        }
    )

    assert response.status_code == 200