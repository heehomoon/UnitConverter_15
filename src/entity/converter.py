def _units_per_meter(unit: str, unit_ratios: dict[str, float]) -> float:
    """Return N where 1 meter = N unit."""
    return unit_ratios[unit]


def to_meter(unit: str, value: float, unit_ratios: dict[str, float]) -> float:
    return value / _units_per_meter(unit, unit_ratios)


def from_meter(meters: float, unit: str, unit_ratios: dict[str, float]) -> float:
    return meters * _units_per_meter(unit, unit_ratios)


def convert_all(unit: str, value: float, unit_ratios: dict[str, float]) -> dict[str, float]:
    meter_value = to_meter(unit, value, unit_ratios)
    return {name: from_meter(meter_value, name, unit_ratios) for name in unit_ratios}
