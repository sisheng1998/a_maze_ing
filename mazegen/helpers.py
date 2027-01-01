from .types import Coordinate


def parse_coordinate(value: str) -> Coordinate:
    if not value and "," not in value:
        raise ValueError("Coordinates must be in 'x,y' format")

    x_str, y_str = value.split(",", 1)
    x = int(x_str.strip())
    y = int(y_str.strip())

    return (x, y)


def parse_boolean(value: str) -> bool:
    value = value.strip().lower()

    return value == "true"
