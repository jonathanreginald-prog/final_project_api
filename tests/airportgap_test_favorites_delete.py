import requests
from utils.config import *

def testClearAllFavorites(getTokenByLogin):
    headers = {"Authorization": f"Bearer token={getTokenByLogin}"}

    response = requests.delete(f"{baseUrl}/favorites", headers=headers)
    assert response.status_code == 204

def testClearAllFavoritesInvalidToken():
    headers = {"Authorization": f"Bearer token=invalid_token"}

    response = requests.delete(f"{baseUrl}/favorites", headers=headers)
    assert response.status_code == 401

def testClearAllFavoritesInvalidID(getTokenByLogin):
    headers = {"Authorization": f"Bearer token={getTokenByLogin}"}

    response = requests.delete(f"{baseUrl}/favorites", headers=headers)
    assert response.status_code == 204