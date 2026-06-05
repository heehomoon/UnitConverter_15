def to_meter(unit: str, value: float, unit_ratios: dict[str, float]) -> float:
    return value / unit_ratios[unit]
