import sqlite3

DB_PATH = "data/chesslens.db"

def init_db(conn):
    """
    Initializes the database by creating the necessary tables.
    """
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

    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS players (
            id TEXT PRIMARY KEY,
            name TEXT NOT NULL,
            title TEXT
        )
        """
    )

def save_player(conn, player):
    """
    Saves a player dictionary to the database.
    """
    conn.execute(
        """
        INSERT INTO players 
            (id, name, title)
        VALUES (?, ?, ?)
        ON CONFLICT(id) DO UPDATE SET name = excluded.name, title = excluded.title
        """,
        (
            player["id"],
            player["name"],
            player.get("title")
        )
    )

def save_games(conn, games):
    """
    Saves a list of game dictionaries to the database.
    """
    # Insert every game, skipping duplicates
    for game in games:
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

        # Save the game's players
        save_player(conn, game["players"]["white"]["user"])
        save_player(conn, game["players"]["black"]["user"])

def load_games_from_db(conn):
    """
    Loads all games from the database.
    """
    # Make sure the connection returns rows
    conn.row_factory = sqlite3.Row
    # Run a query to select all games and return them
    return conn.execute("SELECT * FROM games").fetchall()