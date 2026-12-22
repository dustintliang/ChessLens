import json

GAMES_PATH = "data/games.ndjson"

def load_games(path):
    """
    Load games from a JSON lines file and return them as a list of dictionaries.
    """
    games = []
    with open(path, "r") as f:
        for line in f:
            game = json.loads(line)
            games.append(game)
    return games

def user_color(game, username):
    """
    Determine the color of the user in a given game.
    Returns "white" if the user is playing as white, "black" if playing as black, or None if not found.
    """
    if game["players"]["white"]["user"]["id"] == username.lower():
        return "white"
    elif game["players"]["black"]["user"]["id"] == username.lower():
        return "black"
    else:
        return None