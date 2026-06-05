from entity.converter import convert_all

from boundary.parser import parse_input


def format_table(raw: str, unit_ratios: dict[str, float]) -> str:
    unit, value = parse_input(raw)
    results = convert_all(unit, value, unit_ratios)
    lines = [f"{value} {unit} = {results[name]} {name}" for name in results]
    return "\n".join(lines)
