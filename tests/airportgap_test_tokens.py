import requests
from utils.config import *
from data.data import *

def testGetToken():
    payload = {
            "email": loginData["valid_user"]["email"],
            "password": loginData["valid_user"]["password"]
        }
    response = requests.post(f"{baseUrl}/tokens", json=payload)
    assert response.status_code == 200

def testGetTokenInvalid():
    payload = {
            "email": loginData["invalid_user"]["email"],
            "password": loginData["invalid_user"]["password"]
        }
    response = requests.post(f"{baseUrl}/tokens", json=payload)
    assert response.status_code == 401