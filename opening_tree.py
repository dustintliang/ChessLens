import json

class TrieNode:
    def __init__(self):
        self.count = 0
        self.children = {}

class OpeningTree:
    def __init__(self, max_plies):
        self.root = TrieNode()
        self.max_plies = max_plies

    def insert(self, moves):
        """
        Walks down the trie, creating nodes as necessary, and increments the 
        count for each node visited.
        """
        # Start walking from the root
        node = self.root
        # Count the game at the root
        node.count += 1
        for move in moves[:self.max_plies]:
            if move not in node.children:
                node.children[move] = TrieNode()
            node = node.children[move]
            node.count += 1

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
tree.insert(["e4", "c5", "Nf3"])
assert tree.root.count == 1, f"expected 1, got {tree.root.count}"
assert tree.root.children["e4"].count == 1

tree.insert(["e4", "e5", "Nf3"])
assert tree.root.count == 2, f"expected 2, got {tree.root.count}"
assert tree.root.children["e4"].count == 2
assert set(tree.root.children["e4"].children) == {"c5", "e5"}
assert tree.root.children["e4"].children["c5"].count == 1
assert tree.root.children["e4"].children["e5"].count == 1

# max_plies cuts games off
short_tree = OpeningTree(2)
short_tree.insert(["e4", "e5", "Nf3", "Nc6"])
assert short_tree.lookup(["e4", "e5"]) is not None
assert short_tree.lookup(["e4", "e5", "Nf3"]) is None

# ---Lookup tests (fake games)---
assert tree.lookup(["e4"]).count == 2
assert tree.lookup([]) is tree.root
assert tree.lookup(["e4", "h5"]) is None
assert tree.lookup(["d4"]) is None

print("All tests passed")

# ---Real games (exploring, not tests)---
real_tree = OpeningTree(20)
with open("data/games.ndjson", "r") as f:
    for line in f:
        game = json.loads(line)
        if game["players"]["white"]["user"]["id"] == "greatesttilt":
            real_tree.insert(game["moves"].split())

print("White games:", real_tree.root.count)

print("\nReplies to 1.e4:")
for move, child in real_tree.root.children["e4"].children.items():
    print(move, child.count)

print("\nMy second move vs the Caro-Kann:")
caro = real_tree.lookup(["e4", "c6"])
if caro is not None:
    for move, child in caro.children.items():
        print(move, child.count)