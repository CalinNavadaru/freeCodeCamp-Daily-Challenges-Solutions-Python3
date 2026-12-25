def get_bingo_letter(n: int) -> str:
    s = "BINGO"
    index = n // 15 - 1 * (n % 15 == 0)
    return s[index]