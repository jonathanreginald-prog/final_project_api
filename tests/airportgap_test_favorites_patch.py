import requests
from utils.config import *
from data.data import *

def testPatchFavorites(getTokenByLogin):
    headers = {"Authorization": f"Bearer token={getTokenByLogin}"}

    payload = {
            "note": inputFavoritesData["valid_favorite"]["new_note"]
        }

    response = requests.patch(f"{baseUrl}/favorites/50107", headers=headers, json=payload)
    json_response = response.json()
    assert json_response["data"]["attributes"]["note"] == inputFavoritesData["valid_favorite"]["new_note"]

def testPatchFavoritesInvalidToken():
    headers = {"Authorization": f"Bearer token=invalid_token"}

    payload = {
            "note": inputFavoritesData["valid_favorite"]["new_note"]
        }

    response = requests.patch(f"{baseUrl}/favorites/50107", headers=headers, json=payload)
    assert response.status_code == 401

def testPatchFavoritesInvalidID(getTokenByLogin):
    headers = {"Authorization": f"Bearer token={getTokenByLogin}"}

    payload = {
            "note": inputFavoritesData["valid_favorite"]["new_note"]
        }

    response = requests.patch(f"{baseUrl}/favorites/67", headers=headers, json=payload)
    assert response.status_code == 404