def separate_letters_and_numbers(s: str) -> str:
    r = []
    for i in range(0, len(s) - 1):
        r.append(s[i])
        if s[i].isalpha() and s[i + 1].isdigit() or s[i].isdigit() and s[
            i + 1
        ].isalpha():
            r.append("-")
    r.append(s[-1])
    return "".join(r)
