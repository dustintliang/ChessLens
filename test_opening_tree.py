from opening_tree import OpeningTree, TrieNode
from games import load_games, user_color, GAMES_PATH


def make_tree():
    """
    Builds a small tree from three fake games:
    1. e4 c5 Nf3 (white wins)
    2. e4 e5 Nf3 (black wins)
    3. d4 d5 (draw)
    """
    tree = OpeningTree(20)
    tree.insert(["e4", "c5", "Nf3"], "white")
    tree.insert(["e4", "e5", "Nf3"], "black")
    tree.insert(["d4", "d5"], None)
    return tree


# ---Insert---

def test_insert_counts_root():
    tree = OpeningTree(20)
    tree.insert(["e4", "e5", "Nf3"], "white")
    assert tree.root.count == 1
    assert tree.root.children["e4"].count == 1


def test_insert_shares_common_moves():
    tree = make_tree()
    assert tree.root.count == 3
    assert tree.root.children["e4"].count == 2


def test_insert_branches():
    tree = make_tree()
    e4 = tree.root.children["e4"]
    assert set(e4.children) == {"c5", "e5"}
    assert e4.children["c5"].count == 1
    assert e4.children["e5"].count == 1


def test_max_plies():
    tree = OpeningTree(2)
    tree.insert(["e4", "e5", "Nf3", "Nc6"], "white")
    assert tree.lookup(["e4", "e5"]) is not None
    assert tree.lookup(["e4", "e5", "Nf3"]) is None


# ---Results---

def test_results_at_root():
    tree = make_tree()
    assert tree.root.white_wins == 1
    assert tree.root.black_wins == 1
    assert tree.root.draws == 1


def test_results_per_branch():
    tree = make_tree()
    e4 = tree.lookup(["e4"])
    c5 = tree.lookup(["e4", "c5"])
    e5 = tree.lookup(["e4", "e5"])
    assert (e4.white_wins, e4.black_wins, e4.draws) == (1, 1, 0)
    assert (c5.white_wins, c5.black_wins, c5.draws) == (1, 0, 0)
    assert (e5.white_wins, e5.black_wins, e5.draws) == (0, 1, 0)


def test_results_add_up_to_count():
    tree = make_tree()
    for moves in [[], ["e4"], ["e4", "c5"], ["e4", "e5"], ["d4"]]:
        node = tree.lookup(moves)
        assert node.white_wins + node.black_wins + node.draws == node.count


# ---Lookup---

def test_lookup_found():
    tree = make_tree()
    assert tree.lookup(["e4"]).count == 2
    assert tree.lookup(["d4"]).count == 1


def test_lookup_empty_returns_root():
    tree = make_tree()
    assert tree.lookup([]) is tree.root


def test_lookup_missing_returns_none():
    tree = make_tree()
    assert tree.lookup(["e4", "h5"]) is None
    assert tree.lookup(["c4"]) is None


# ---Score---

def test_score():
    tree = make_tree()
    assert tree.root.score("white") == 0.5
    assert tree.root.score("black") == 0.5
    assert tree.lookup(["e4", "c5"]).score("white") == 1.0
    assert tree.lookup(["e4", "e5"]).score("white") == 0.0
    assert tree.lookup(["d4"]).score("white") == 0.5


def test_score_empty_node_is_none():
    assert TrieNode().score("white") is None