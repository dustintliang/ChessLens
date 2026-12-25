def user_color(game, username):
    """
    Determine the color of the user in a given game.
    Returns "white" if the user is playing as white, "black" if playing as black, or None if not found.
    """
    if game["white"] == username.lower():
        return "white"
    elif game["black"] == username.lower():
        return "black"
    else:
        return None