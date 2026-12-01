import requests
from utils.config import *

def testGetAirportsByID():
    response = requests.get(f"{baseUrl}/airports/CGK")
    json_response = response.json()
    # assert response.status_code == 200
    assert json_response["data"]["attributes"]["name"] == "Soekarno-Hatta International Airport"

def testGetAirportsByInvalidID():
    response = requests.get(f"{baseUrl}/airports/ZZZ")
    assert response.status_code == 404