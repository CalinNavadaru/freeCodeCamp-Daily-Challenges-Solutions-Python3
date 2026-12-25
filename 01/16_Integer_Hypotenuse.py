import math


def is_integer_hypotenuse(a: int, b: int) -> bool:
    return math.sqrt(a ** 2 + b ** 2).is_integer()
