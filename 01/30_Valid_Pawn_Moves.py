def find_pawn_moves(position: str) -> list[str]:
    if position[1] == "2":
        return [position[0] + "3", position[0] + "4"]
    return [position[0] + str((ord(position[1]) - ord('0') + 1))]
