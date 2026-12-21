import json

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

# ---Insert tests (fake games)---
tree = OpeningTree(20)
tree.insert(["e4", "c5", "Nf3"], "white")
assert tree.root.count == 1, f"expected 1, got {tree.root.count}"
assert tree.root.children["e4"].count == 1

tree.insert(["e4", "e5", "Nf3"], "black")
assert tree.root.count == 2, f"expected 2, got {tree.root.count}"
assert tree.root.children["e4"].count == 2
assert set(tree.root.children["e4"].children) == {"c5", "e5"}
assert tree.root.children["e4"].children["c5"].count == 1
assert tree.root.children["e4"].children["e5"].count == 1

tree.insert(["d4", "d5"], None)  # a draw

# ---Result tests---
# Root sees all 3 games
assert tree.root.white_wins == 1
assert tree.root.black_wins == 1
assert tree.root.draws == 1

# e4 node sees only the two e4 games
e4 = tree.lookup(["e4"])
assert (e4.white_wins, e4.black_wins, e4.draws) == (1, 1, 0)

# Each branch only sees its own game's result
c5 = tree.lookup(["e4", "c5"])
assert (c5.white_wins, c5.black_wins, c5.draws) == (1, 0, 0)
e5 = tree.lookup(["e4", "e5"])
assert (e5.white_wins, e5.black_wins, e5.draws) == (0, 1, 0)

# Results always add up to count
for node in [tree.root, e4, c5, e5]:
    assert node.white_wins + node.black_wins + node.draws == node.count

# max_plies cuts games off
short_tree = OpeningTree(2)
short_tree.insert(["e4", "e5", "Nf3", "Nc6"], "white")
assert short_tree.lookup(["e4", "e5"]) is not None
assert short_tree.lookup(["e4", "e5", "Nf3"]) is None

# ---Lookup tests (fake games)---
assert tree.lookup(["e4"]).count == 2
assert tree.lookup([]) is tree.root
assert tree.lookup(["e4", "h5"]) is None
assert tree.lookup(["d4"]).count == 1
assert tree.lookup(["c4"]) is None

# ---Score tests (fake games)---
assert tree.root.score("white") == 0.5 
assert tree.root.score("black") == 0.5
assert c5.score("white") == 1.0 
assert e5.score("white") == 0.0
assert tree.lookup(["d4"]).score("white") == 0.5
assert TrieNode().score("white") is None

print("All tests passed")

# ---Real games (exploring, not tests)---
real_tree = OpeningTree(20)
with open("data/games.ndjson", "r") as f:
    for line in f:
        game = json.loads(line)
        if game["players"]["white"]["user"]["id"] == "greatesttilt":
            real_tree.insert(game["moves"].split(), game.get("winner"))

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