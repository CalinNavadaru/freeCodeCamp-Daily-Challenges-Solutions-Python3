def is_sorted(arr: list[float]) -> str:
    if len(arr) == 1:
        return "Not sorted"

    order = arr[0] < arr[1]
    for i in range(1, len(arr) - 1):
        if order != (arr[i] < arr[i + 1]):
            return "Not sorted"

    return "Ascending" if order else "Descending"
