def direction(number):
    if number> 0:
        return 1
    elif number < 0:
        return -1
    else:
        return 0

def move_player(player, command, walls):
    movements={
        "w":(-1, 0),
        "a":(0, -1),
        "s":(1, 0),
        "d":(0, 1)
        }
    change = movements[command]

    new_position = (
        player[0]+change[0],
        player[1]+change[1]
        )
    if new_position in walls:
        return player
    return new_position

def move_monster(monster , player , walls):
    row_diff = player[0] - monster[0]
    col_diff = player[1] - monster[1]

    if abs(col_diff) >= abs(row_diff):
        sideways_position =(
            monster[0], monster[1]+ direction(col_diff)
            )
        if sideways_position not in walls:
            return sideways_position
        vertical_position = (
            monster[0]+ direction(row_diff),
            monster[1]
        )

        if vertical_position not in walls:
            return vertical_position
    else:
        vertical_position =(
            monster[0] + direction(row_diff),
            monster[1]
            )
        if vertical_position not in walls:
            return vertical_position
        sideways_position = (
            monster[0],
            monster[1] + direction(col_diff)
        )
        if sideways_position not in walls:
            return sideways_position
    return monster

def game_status(player , monster, exit_position, coins):
    if player == monster:
        return "lost"
    elif player == exit_position and len(coins) == 0:
        return "won"
    else:
        return "playing"
    

























    
