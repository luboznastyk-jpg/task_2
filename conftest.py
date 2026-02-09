import pytest
import requests
from helpers import Generator
from urls import Url

@pytest.fixture(scope="function")
def user_data_creation_and_clean_up():
    user_body = Generator.user_data()
    response = requests.post(Url.CREATE_USER, json=user_body, verify=False)
    body = response.json()
    assert response.status_code == 200
    token = body['accessToken']
    yield {
        "email": user_body["email"],
        "password": user_body["password"],
        "name": user_body["name"],
        "access_token": token
    }
    requests.delete(Url.GET_USER_INFO, headers={"Authorization": f"Bearer {token}"}, verify=False)

