def to_consonant_case(s: str) -> str:
    r = []
    for c in s:
        if c.isalpha():
            if c in "AEIOUaeiou":
                r.append(c.lower())
            else:
                r.append(c.upper())
        elif c == "-":
            r.append("_")
        else:
            r.append(c)

    return "".join(r)
