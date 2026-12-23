import sqlite3
from games import load_games, user_color, GAMES_PATH

DB_PATH = "data/chesslens.db"

# Open/create the database file
conn = sqlite3.connect(DB_PATH)

# Make the table the first time the program is run
conn.execute(
    """
    CREATE TABLE IF NOT EXISTS games (
        id TEXT PRIMARY KEY,
        white TEXT NOT NULL,
        black TEXT NOT NULL,
        winner TEXT,
        speed TEXT,
        opening_name TEXT,
        moves TEXT,
        created_at INTEGER
    )
    """
)

# Insert every game, skipping duplicates
for game in load_games(GAMES_PATH):
    conn.execute(
        """
        INSERT OR IGNORE INTO games 
            (id, white, black, winner, speed, opening_name, moves, created_at)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """,
        (
            game["id"],
            game["players"]["white"]["user"]["id"],
            game["players"]["black"]["user"]["id"],
            game.get("winner"),
            game.get("speed"),
            game.get("opening", {}).get("name"),
            game.get("moves"),
            game.get("createdAt")
        )
    )

# Save changes
conn.commit()

# Close the connection
conn.close()