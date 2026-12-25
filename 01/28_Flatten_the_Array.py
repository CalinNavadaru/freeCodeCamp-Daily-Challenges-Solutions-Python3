def flatten(arr: list) -> list:
    r = []
    for element in arr:
        if not isinstance(element, list):
            r.append(element)
        else:
            r.extend(flatten(element))
    return r