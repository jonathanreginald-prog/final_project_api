import requests
from utils.config import *

def testClearAllFavorites(getTokenByLogin):
    headers = {"Authorization": f"Bearer token={getTokenByLogin}"}

    response = requests.delete(f"{baseUrl}/favorites/50107", headers=headers)
    assert response.status_code == 204