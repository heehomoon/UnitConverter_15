def to_meter(unit: str, value: float, unit_ratios: dict[str, float]) -> float:
    return value / unit_ratios[unit]


def from_meter(meters: float, unit: str, unit_ratios: dict[str, float]) -> float:
    return meters * unit_ratios[unit]


def convert_all(unit: str, value: float, unit_ratios: dict[str, float]) -> dict[str, float]:
    meters = to_meter(unit, value, unit_ratios)
    return {name: from_meter(meters, name, unit_ratios) for name in unit_ratios}
