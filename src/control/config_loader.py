import json

from control.errors import ConfigError


def load(content: str) -> dict:
    try:
        return json.loads(content)
    except json.JSONDecodeError as exc:
        raise ConfigError("invalid json") from exc
