def nth_fibonacci(n: int) -> int:
    if n == 1:
        return 0
    if n <= 3:
        return 1
    a = 1
    b = 1
    c = 0
    for i in range(0, n - 3):
        c = a + b
        a = b
        b = c
    return c