import requests
from utils.config import *

def testGetAirports():
    response = requests.get(f"{baseUrl}/airports")
    assert response.status_code == 200

def testGetAirportsTypoPath():
    response = requests.get(f"{baseUrl}/airport")
    assert response.status_code == 404