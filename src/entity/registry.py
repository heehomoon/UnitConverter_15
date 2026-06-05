_DEFAULT_RATIOS: dict[str, float] = {
    "meter": 1.0,
    "feet": 3.28084,
    "yard": 1.09361,
}

_ratios: dict[str, float] = dict(_DEFAULT_RATIOS)


def _units_per_meter_from_meters_per_unit(meters_per_unit: float) -> float:
    """Convert 1 unit = N meters into 1 meter = N units."""
    return 1.0 / meters_per_unit


def get_ratios() -> dict[str, float]:
    return dict(_ratios)


def register(name: str, meters_per_unit: float) -> None:
    _ratios[name] = _units_per_meter_from_meters_per_unit(meters_per_unit)


def reset_registry() -> None:
    global _ratios
    _ratios = dict(_DEFAULT_RATIOS)
