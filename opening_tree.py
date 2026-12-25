import sqlite3

from games import user_color
from db import load_games_from_db, DB_PATH

class TrieNode:
    def __init__(self):
        self.count = 0
        self.children = {}
        self.white_wins = 0
        self.black_wins = 0
        self.draws = 0

    def record(self, winner):
        """
        Records the result of a game at this node.
        """
        self.count += 1
        if winner == "white":
            self.white_wins += 1
        elif winner == "black":
            self.black_wins += 1
        else:
            self.draws += 1

    def score(self, color):
        """
        Returns the score (0.0 to 1.0) for the given color at this node.
        """
        # If no games have been played at this node, return None
        if self.count == 0:
            return None
        if color == "white":
            return (self.white_wins + 0.5 * self.draws) / self.count
        else:
            return (self.black_wins + 0.5 * self.draws) / self.count

class OpeningTree:
    def __init__(self, max_plies):
        self.root = TrieNode()
        self.max_plies = max_plies

    def insert(self, moves, winner):
        """
        Walks down the trie, creating nodes as necessary, and records the result
        for each node visited.
        """
        # Start walking from the root
        node = self.root
        # Record the result at the root node
        node.record(winner)
        for move in moves[:self.max_plies]:
            if move not in node.children:
                node.children[move] = TrieNode()
            node = node.children[move]
            # Record the result at this node
            node.record(winner)

    def lookup(self, moves):
        """
        Walks down the trie following the moves and returns the node at the end
        of the path. Returns None if any move is not found.
        """
        node = self.root
        for move in moves:
            if move not in node.children:
                return None
            node = node.children[move]
        return node

if __name__ == "__main__":
    # ---Real games (exploring, not tests)---
    real_tree = OpeningTree(20)
    # Open a connection to the database
    conn = sqlite3.connect(DB_PATH)
    # Load the games from the database
    games = load_games_from_db(conn)
    # Close the connection to the database
    conn.close()

    # Go through each game and insert it into the opening tree
    for game in games:
        color = user_color(game, "GreatestTilt")
        if color == "white":
            real_tree.insert(game["moves"].split(), game["winner"])

    print("White games:", real_tree.root.count)
    print("Results as White:", real_tree.root.white_wins, real_tree.root.black_wins, real_tree.root.draws)

    print("\nReplies to 1.e4:")
    for move, child in real_tree.root.children["e4"].children.items():
        print(f"{move}: {child.count} games, {child.score('white'):.0%}")

    print("\nMy second move vs the Caro-Kann:")
    caro = real_tree.lookup(["e4", "c6"])
    if caro is not None:
        for move, child in caro.children.items():
            print(f"{move}: {child.count} games, {child.score('white'):.0%}")