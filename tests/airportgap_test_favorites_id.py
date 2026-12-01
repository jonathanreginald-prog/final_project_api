import requests
from utils.config import *

def testGetFavoritesByID(getTokenByLogin):
    headers = {"Authorization": f"Bearer token={getTokenByLogin}"}

    response = requests.get(f"{baseUrl}/favorites/50107", headers=headers)
    json_response = response.json()
    assert json_response["data"]["attributes"]["airport"]["name"] == "Soekarno-Hatta International Airport"

def testGetFavoritesInvalidToken():
    headers = {"Authorization": f"Bearer token=invalid_token"}

    response = requests.get(f"{baseUrl}/favorites/50107", headers=headers)
    assert response.status_code == 401
    # print(response.status_code)
    # print(response.text)

def testGetFavoritesByIDNotFound(getTokenByLogin):
    headers = {"Authorization": f"Bearer token={getTokenByLogin}"}

    response = requests.get(f"{baseUrl}/favorites/67", headers=headers)
    assert response.status_code == 404