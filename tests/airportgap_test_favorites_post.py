import requests
from utils.config import *
from data.data import *

def testGetFavorites(getTokenByLogin):
    headers = {"Authorization": f"Bearer token={getTokenByLogin}"}

    payload = {
            "airport_id": inputFavoritesData["valid_favorite"]["airport_id"],
            "note": inputFavoritesData["valid_favorite"]["note"]
        }

    response = requests.post(f"{baseUrl}/favorites", headers=headers, json=payload)
    assert response.status_code == 201

def testGetFavoritesInvalidToken():
    headers = {"Authorization": f"Bearer token=INVALID TOKEN"}

    payload = {
            "airport_id": inputFavoritesData["invalid_favorite"]["airport_id"],
        }

    response = requests.post(f"{baseUrl}/favorites", headers=headers, json=payload)
    assert response.status_code == 401

def testGetFavoritesInvalidAirportID(getTokenByLogin):
    headers = {"Authorization": f"Bearer token={getTokenByLogin}"}

    payload = {
            "airport_id": inputFavoritesData["invalid_favorite"]["airport_id"],
        }

    response = requests.post(f"{baseUrl}/favorites", headers=headers, json=payload)
    assert response.status_code == 422