class FormatError(Exception):
    pass


class NegativeValueError(Exception):
    pass


def parse_input(raw: str) -> tuple[str, float]:
    if not raw or not raw.strip():
        raise FormatError("형식 오류")

    if ":" not in raw:
        raise FormatError("형식 오류")

    unit, value_str = raw.split(":", 1)
    if not unit.strip():
        raise FormatError("형식 오류")

    try:
        value = float(value_str)
    except ValueError as exc:
        raise FormatError("형식 오류") from exc

    if value < 0:
        raise NegativeValueError("음수 거부")

    return unit.strip(), value
