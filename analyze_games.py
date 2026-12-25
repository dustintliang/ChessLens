from collections import Counter
import sqlite3

from games import user_color
from db import load_games_from_db, DB_PATH

# Keep track of the number of wins, losses, and draws
results = {"white": {"win": 0, "loss": 0, "draw": 0}, "black": {"win": 0, "loss": 0, "draw": 0}}
# Keep track of the first moves played
first_moves = Counter()
# Keep track of openings played
openings = { "white": Counter(), "black": Counter() }

# Open a connection to the database
conn = sqlite3.connect(DB_PATH)
# Load the games from the database
games = load_games_from_db(conn)
# Close the connection to the database
conn.close()

# Go through each game and analyze it
for game in games:
    # Determine the user's color in this game
    color = user_color(game, "GreatestTilt")

    # Find who won (user's perspective)
    if game["winner"] is None:
        results[color]["draw"] += 1
    elif game["winner"] == color:
        results[color]["win"] += 1
    else:
        results[color]["loss"] += 1

    # Record the first move played for the game if the user was playing as white
    if color == "white":
        first_move = game["moves"].split()[0]
        first_moves[first_move] += 1

    # Record the opening played for the game
    if game["opening_name"] is not None:
        openings[color][game["opening_name"]] += 1

# Print the game results
for color in results:
    print(f"{color.capitalize()} games:")
    print(f"Wins: {results[color]['win']}")
    print(f"Losses: {results[color]['loss']}")
    print(f"Draws: {results[color]['draw']}\n")

# Print the most common first moves as white
print("Most common first moves played as white:")
print(first_moves.most_common(5))
print()

# Print the most common openings played as white and black
print("Most common openings played as white:")
print(openings["white"].most_common(5))
print()
print("Most common openings played as black:")
print(openings["black"].most_common(5))
print()