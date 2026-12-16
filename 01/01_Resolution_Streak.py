def resolution_streak(days: list[list[int]]) -> str:
    for index, day in enumerate(days):
        if not (day[0] >= 10_000 and day[1] <= 120 and day[2] >= 5):
            return f"Resolution failed on day {index + 1}: {index} day streak."
    return f"Resolution on track: {len(days)} day streak."
