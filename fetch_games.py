import requests
import os
from dotenv import load_dotenv

load_dotenv()

token = os.environ["LICHESS_TOKEN"]
URL = "https://lichess.org/api/games/user/GreatestTilt"
params = {"max": 5, "perfType": "blitz", "opening": "true", "evals": "true"}
headers = {"Accept": "application/x-ndjson", "Authorization": "Bearer " + token}

response = requests.get(URL, params=params, headers=headers)
print(response.status_code)
print(response.url)
print(response.text[:300])