import requests
from utils.config import *

def testGetFavorites(getTokenByLogin):
    headers = {"Authorization": f"Bearer token={getTokenByLogin}"}

    response = requests.get(f"{baseUrl}/favorites", headers=headers)
    assert response.status_code == 200
    print(response.status_code)
    print(response.text)

def testGetFavoritesInvalidToken():
    headers = {"Authorization": f"Bearer token=invalid_token"}

    response = requests.get(f"{baseUrl}/favorites", headers=headers)
    assert response.status_code == 401
    # print(response.status_code)
    # print(response.text)