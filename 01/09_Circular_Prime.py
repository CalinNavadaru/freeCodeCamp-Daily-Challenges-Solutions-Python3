import math


def is_prime(n: int) -> bool:
    if n % 2 == 0:
        return False
    for i in range(3, n, 2):
        if n % i == 0:
            return False
    return True


def is_circular_prime(n):
    order = int(math.log10(n))

    if not is_prime(n):
        return False

    for i in range(order):
        last_digit = n % 10
        n //= 10
        n = last_digit * pow(10, order) + n
        if not is_prime(n):
            return False

    return True
