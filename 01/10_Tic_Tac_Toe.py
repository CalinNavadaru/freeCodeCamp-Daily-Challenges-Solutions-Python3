def tic_tac_toe(board: list[list[str]]) -> str:
    for row in board:
        if all(row[i] == row[0] for i in range(1, 3)):
            return f"{row[0]} wins"
    for column in range(0, 3):
        if all(board[i][column] == board[0][column] for i in range(1, 3)):
            return f"{board[0][column]} wins"
    if all(board[i][i] == board[0][0] for i in range(1, 3)):
        return f"{board[0][0]} wins"
    if all(board[i][2 - i] == board[0][2] for i in range(1, 3)):
        return f"{board[0][2]} wins"
    return "Draw"
