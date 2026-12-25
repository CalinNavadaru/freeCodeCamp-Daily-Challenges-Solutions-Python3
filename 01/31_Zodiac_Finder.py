import datetime
from collections import OrderedDict

MONTHS_DAYS = OrderedDict({
    1: 31,
    2: 29,
    3: 31,
    4: 30,
    5: 31,
    6: 30,
    7: 31,
    8: 31,
    9: 30,
    10: 31,
    11: 30,
    12: 31,
})


def get_day_of_the_year(month: int, day: int):
    result = 0
    for month in range(1, month):
        result += MONTHS_DAYS[month]
    result += day
    return result


def get_sign(date_str: str) -> str:
    date = datetime.date.fromisoformat(date_str)
    day_in_year = get_day_of_the_year(date.month, date.day)
    if get_day_of_the_year(3, 21) <= day_in_year <= get_day_of_the_year(4, 19):
        return "Aries"
    if get_day_of_the_year(4, 20) <= day_in_year <= get_day_of_the_year(5, 20):
        return "Taurus"
    if get_day_of_the_year(5, 21) <= day_in_year <= get_day_of_the_year(6, 20):
        return "Gemini"
    if get_day_of_the_year(6, 21) <= day_in_year <= get_day_of_the_year(7, 22):
        return "Cancer"
    if get_day_of_the_year(7, 23) <= day_in_year <= get_day_of_the_year(8, 22):
        return "Leo"
    if get_day_of_the_year(8, 23) <= day_in_year <= get_day_of_the_year(9, 22):
        return "Virgo"
    if get_day_of_the_year(9, 23) <= day_in_year <= get_day_of_the_year(10, 22):
        return "Libra"
    if get_day_of_the_year(10, 23) <= day_in_year <= get_day_of_the_year(11, 21):
        return "Scorpio"
    if get_day_of_the_year(11, 22) <= day_in_year <= get_day_of_the_year(12, 21):
        return "Sagittarius"
    if get_day_of_the_year(1, 20) <= day_in_year <= get_day_of_the_year(2, 18):
        return "Aquarius"
    if get_day_of_the_year(2, 19) <= day_in_year <= get_day_of_the_year(3, 20):
        return "Pisces"
    return "Capricorn"
