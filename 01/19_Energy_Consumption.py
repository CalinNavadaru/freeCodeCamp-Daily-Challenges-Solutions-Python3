CALORIES_TO_JOULES = 4184
WATTS_TO_JOULES = 3600


def compare_energy(calories_burned: int, watt_hours_used: int) -> str:
    calories_joules = calories_burned * CALORIES_TO_JOULES
    watts_joules = watt_hours_used * WATTS_TO_JOULES

    if calories_joules < watts_joules:
        return "Devices"
    if calories_joules > watts_joules:
        return "Workout"
    return "Equal"
