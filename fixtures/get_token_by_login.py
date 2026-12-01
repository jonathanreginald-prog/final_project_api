import pytest
import requests
from data.data import loginData
from utils.config import *

@pytest.fixture
def getTokenByLogin():
    payload = {
        "email": loginData["valid_user"]["email"],
        "password": loginData["valid_user"]["password"]
    }
    response = requests.post(f"{baseUrl}/tokens", json=payload)
    assert response.status_code == 200
    json_response = response.json()
    token = response.json()["token"]
    return token