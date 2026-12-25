KNIGHT_STEPS_TUPLES = [
    (-2, -1),
    (-2, +1),
    (-1, +2),
    (+1, +2),
    (+2, +1),
    (+2, -1),
    (+1, -2),
    (-1, -2),
]


def knight_moves(position: str) -> int:
    count = 0
    x, y = int(ord(position[0]) - ord("A") + 1), int(position[1])
    for step in KNIGHT_STEPS_TUPLES:
        new_x = x + step[0]
        new_y = y + step[1]
        if 1 <= new_x <= 8 and 1 <= new_y <= 8:
            count += 1
    return count
