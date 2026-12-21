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

# ---Insert tests---
tree = OpeningTree(20)
# Quick test with a fake game
tree.insert(["e4", "c5", "Nf3"])
print(tree.root.count)  # Should print 1
print(tree.root.children["e4"].count)  # Should print 1

# Quick test with another fake game
tree.insert(["e4", "e5", "Nf3"])
print(tree.root.count)  # Should print 2
print(tree.root.children["e4"].count)  # Should print 2
# Should print c5 1 and e5 1
for move, child in tree.root.children["e4"].children.items():
    print(move, child.count)

# Test with a real games
real_tree = OpeningTree(20)
with open("data/games.ndjson", "r") as f:
    for line in f:
        game = json.loads(line)
        if game["players"]["white"]["user"]["id"] == "greatesttilt":
            moves = game["moves"].split()
            real_tree.insert(moves)

print(real_tree.root.count)  # Should print 26

# Should print e4 26
for move, child in real_tree.root.children.items():
    print(move, child.count)

# Opponents' replies to 1.e4
for move, child in real_tree.root.children["e4"].children.items():
    print(move, child.count)

# ---Lookup tests---
print(real_tree.lookup(["e4"]).count)  # Should print 26
print(real_tree.lookup([]).count)  # Should print 26
print(real_tree.lookup(["e4", "h5"]))  # Should print None

# User's second moves against the Caro-Kann
caro = real_tree.lookup(["e4", "c6"])
for move, child in caro.children.items():
    print(move, child.count)