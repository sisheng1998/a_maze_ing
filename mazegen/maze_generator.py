from .constants import REQUIRED_KEYS
from .types import Coordinate
from .helpers import parse_coordinate, parse_boolean


class MazeGenerator:
    def __init__(self, config_file: str = "config.txt") -> None:
        self.width: int = 0
        self.height: int = 0
        self.entry: Coordinate = (0, 0)
        self.exit: Coordinate = (0, 0)
        self.output_file: str = "output.txt"
        self.is_perfect: bool = False
        self.seed: int | None = None

        self._load_config(config_file)
        self._validate_config(config_file)

    def _load_config(self, config_file: str) -> None:
        loaded_keys: set[str] = set()

        try:
            with open(config_file, "r", encoding="utf-8") as file:
                for line_number, line in enumerate(file, start=1):
                    line = line.strip()

                    if not line or line.startswith("#"):
                        continue

                    if "=" not in line:
                        raise ValueError(
                            f"Invalid format - line {line_number}"
                        )

                    key, value = line.split("=", 1)
                    key = key.strip().upper()
                    value = value.strip()

                    if not key:
                        raise ValueError(
                            f"Missing key - line {line_number}"
                        )

                    if not value:
                        raise ValueError(
                            f"Missing value for '{key}' - line {line_number}"
                        )

                    if key in loaded_keys:
                        raise ValueError(
                            f"Duplicate key '{key}' "
                            f"- line {line_number}"
                        )

                    match key:
                        case "WIDTH":
                            self.width = int(value)
                        case "HEIGHT":
                            self.height = int(value)
                        case "ENTRY":
                            self.entry = parse_coordinate(value)
                        case "EXIT":
                            self.exit = parse_coordinate(value)
                        case "OUTPUT_FILE":
                            self.output_file = value
                        case "PERFECT":
                            self.is_perfect = parse_boolean(value)
                        case "SEED":
                            self.seed = int(value)
                        case _:
                            raise ValueError(
                                f"Unknown configuration key '{key}' "
                                f"- line {line_number}"
                            )

                    loaded_keys.add(key)

            missing_keys: list[str] = sorted(REQUIRED_KEYS - loaded_keys)

            if missing_keys:
                raise ValueError(
                    "Missing required key(s): "
                    f"{', '.join(missing_keys)}"
                )
        except (OSError, ValueError) as e:
            raise ValueError(f"{e} ({config_file})") from e

    def _validate_config(self, config_file: str) -> None:
        try:
            if self.width <= 0:
                raise ValueError("WIDTH must be greater than 0")

            if self.height <= 0:
                raise ValueError("HEIGHT must be greater than 0")

            for name, (x, y) in (
                ("ENTRY", self.entry),
                ("EXIT", self.exit)
            ):
                if x < 0 or y < 0:
                    raise ValueError(
                        f"{name} coordinates must be non-negative"
                    )

                if x >= self.width or y >= self.height:
                    raise ValueError(f"{name} coordinates out of bounds")

            if self.entry == self.exit:
                raise ValueError(
                    "ENTRY and EXIT coordinates must be different"
                )

            if self.seed is not None and self.seed < 0:
                raise ValueError("SEED must be non-negative")
        except ValueError as e:
            raise ValueError(f"{e} ({config_file})") from e
