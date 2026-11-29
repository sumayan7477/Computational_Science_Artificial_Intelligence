# Exercise 12.4 - Dungeon Escape, the game program
# GIVEN FILE: you don't need to change this file, and you don't submit it.
#
# This program uses the functions in YOUR file dungeon_functions.py.
# Put both files in the same folder and play:
#     python dungeon_game.py

from dungeon_functions import move_player, move_monster, game_status

LEVEL = [
    "##########",
    "#P..$...E#",
    "#.##.###.#",
    "#$.#...M.#",
    "#..#.##..#",
    "#....$...#",
    "##########",
]

COMMANDS = ["w", "a", "s", "d"]


def read_level(level):
    """Read the map and return the game state as a dictionary.

    Positions are tuples (row, col). (0, 0) is the top-left corner.
    """
    game = {
        "walls": [],
        "coins": [],
        "player": None,
        "monster": None,
        "exit": None,
        "height": len(level),
        "width": len(level[0]),
        "turns": 0,
        "coins_collected": 0,
        "total_coins": 0,
        "status": "playing",
    }
    for row in range(len(level)):
        for col in range(len(level[row])):
            symbol = level[row][col]
            position = (row, col)
            if symbol == "#":
                game["walls"].append(position)
            elif symbol == "$":
                game["coins"].append(position)
                game["total_coins"] = game["total_coins"] + 1
            elif symbol == "P":
                game["player"] = position
            elif symbol == "M":
                game["monster"] = position
            elif symbol == "E":
                game["exit"] = position
    return game


def draw(game):
    """Print the map, one row at a time."""
    for row in range(game["height"]):
        line = ""
        for col in range(game["width"]):
            position = (row, col)
            if position == game["player"]:
                line = line + "P"
            elif position == game["monster"]:
                line = line + "M"
            elif position in game["coins"]:
                line = line + "$"
            elif position == game["exit"]:
                line = line + "E"
            elif position in game["walls"]:
                line = line + "#"
            else:
                line = line + "."
        print(line)


def play_turn(game, command):
    """Play one turn: first the player moves, then the monster."""
    if command not in COMMANDS:
        return

    # 1. The player moves and picks up a coin if there is one.
    game["player"] = move_player(game["player"], command, game["walls"])
    game["turns"] = game["turns"] + 1
    if game["player"] in game["coins"]:
        game["coins"].remove(game["player"])
        game["coins_collected"] = game["coins_collected"] + 1

    # 2. Did the player walk into the monster, or reach the exit?
    game["status"] = game_status(game["player"], game["monster"], game["exit"], game["coins"])
    if game["status"] != "playing":
        return

    # 3. The monster moves. Did it catch the player?
    game["monster"] = move_monster(game["monster"], game["player"], game["walls"])
    game["status"] = game_status(game["player"], game["monster"], game["exit"], game["coins"])


def main():
    """The game loop: draw -> read input -> update the game."""
    game = read_level(LEVEL)
    while game["status"] == "playing":
        draw(game)
        print(f"Coins: {game['coins_collected']}/{game['total_coins']}  Turns: {game['turns']}")
        command = input("Move (w/a/s/d, q to quit): ")
        if command == "q":
            print("Bye!")
            return
        play_turn(game, command)

    draw(game)
    if game["status"] == "won":
        print(f"You escaped with all coins in {game['turns']} turns!")
    else:
        print("The monster caught you!")


if __name__ == "__main__":
    main()