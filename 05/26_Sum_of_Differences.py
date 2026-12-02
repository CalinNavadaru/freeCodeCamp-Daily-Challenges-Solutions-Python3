def sum_of_differences(arr: list[int]):
    return sum(arr[i + 1] - arr[i] for i in range(0, len(arr) - 1))
