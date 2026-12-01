import requests
from utils.config import *

def testAirportDistance():
    payload = {
        "from": "CGK",
        "to": "KIX"
    }

    response = requests.post(f"{baseUrl}/airports/distance", json=payload)
    json_response = response.json()
    # assert response.status_code == 200
    # print(response.status_code)
    # print(response.text)
    assert json_response["data"]["attributes"]["kilometers"] == 5416.749072109367

def testInvalidAirportsIDs():
    payload = {
        "from": "CGK",
        "to": "ZZZ"
    }

    response = requests.post(f"{baseUrl}/airports/distance", json=payload)
    assert response.status_code == 422 #Unable to prcess request. Please enter valid 'from' and 'to' airports.
    # json_response = response.json()
    # print(response.status_code)
    # print(response.text)
    # assert json_response["data"]["attributes"]["kilometers"] == 5416.749072109367