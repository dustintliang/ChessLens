import json
from collections import Counter

# Keep track of the number of wins, losses, and draws
results = {"white": {"win": 0, "loss": 0, "draw": 0}, "black": {"win": 0, "loss": 0, "draw": 0}}
# Keep track of the first moves played
first_moves = Counter()
# Keep track of openings played
openings = { "white": Counter(), "black": Counter() }

# Get the games' JSON data
with open("data/games.ndjson", "r") as f:
    # Each line is a game
    for line in f:
        game = json.loads(line)

        # Find user's color
        if game["players"]["white"]["user"]["id"] == "greatesttilt":
            user_color = "white"
        else:
            user_color = "black"

        # Find who won (user's perspective)
        if "winner" not in game:
            results[user_color]["draw"] += 1
        elif game["winner"] == user_color:
            results[user_color]["win"] += 1
        else:
            results[user_color]["loss"] += 1

        # Record the first move played for the game if the user was playing as white
        if user_color == "white":
            first_move = game["moves"].split()[0]
            first_moves[first_move] += 1

        # Record the opening played for the game
        if "opening" in game:
            openings[user_color][game["opening"]["name"]] += 1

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