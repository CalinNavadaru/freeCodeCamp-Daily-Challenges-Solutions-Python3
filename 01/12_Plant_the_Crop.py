import math

CROP_REQUIRED_SPACE_METERS = {
    "corn": 1,
    "wheat": 0.1,
    "soybeans": 0.5,
    "tomatoes": 0.25,
    "lettuce": 0.2
}

ACRES_TO_METERS = 4046.86
HECTARES_TO_METERS = 10_000


def convert_to_square_meters(size: float, unit: str) -> float:
    if unit == "acres":
        return size * ACRES_TO_METERS
    return size * HECTARES_TO_METERS


def get_number_of_plants(field_size: float, unit: str, crop: str):
    size = convert_to_square_meters(field_size, unit)
    return math.floor(size / CROP_REQUIRED_SPACE_METERS[crop])
