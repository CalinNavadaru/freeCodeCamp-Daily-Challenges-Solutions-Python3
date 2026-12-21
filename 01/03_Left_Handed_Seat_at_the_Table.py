def find_left_handed_seats(table: list[list[str]]) -> int:
    count = 0
    for i in range(0, len(table[0]) - 1):
        count += (table[0][i] == "U" and table[0][i + 1] != "R")
    count += (table[0][-1] == "U")
    for i in range(len(table[1]) - 1, 0, -1):
        count += (table[1][i] == "U" and table[1][i - 1] != "R")
    count += (table[1][0] == "U")
    return count
