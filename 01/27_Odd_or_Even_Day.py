import datetime


def odd_or_even_day(timestamp: int):
    date = datetime.datetime.fromtimestamp(timestamp // 1000, tz=datetime.timezone.utc)
    return "odd" if date.day % 2 != 0 else "even"
