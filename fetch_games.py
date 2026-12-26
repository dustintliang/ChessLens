import os
import sqlite3
import json

import requests
from dotenv import load_dotenv

from db import init_db, save_games, DB_PATH

load_dotenv()

token = os.environ["LICHESS_TOKEN"]
USERNAME = "GreatestTilt"
URL = f"https://lichess.org/api/games/user/{USERNAME}"
params = {"max": 50, "perfType": "blitz", "opening": "true", "evals": "true"}
headers = {"Accept": "application/x-ndjson", "Authorization": "Bearer " + token}

# Get the games from Lichess API
response = requests.get(URL, params=params, headers=headers)
# Status check
response.raise_for_status()
# Turn the response into a list of games
games = [json.loads(line) for line in response.text.splitlines()]
# Initialize the database and save the games
conn = sqlite3.connect(DB_PATH)
init_db(conn)
save_games(conn, games)
conn.commit()
conn.close()