def vowel_case(s: str) -> str:
    r = []
    for c in s:
        v = c
        if c.isalpha():
            if c in "AEIOUaeiou":
                v = c.upper()
            else:
                v = c.lower()
        r.append(v)

    return "".join(r)
