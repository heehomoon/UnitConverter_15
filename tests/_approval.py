import os
from pathlib import Path


def approve(actual: str, golden_path: Path) -> None:
    golden_path = Path(golden_path)
    golden_path.parent.mkdir(parents=True, exist_ok=True)

    if os.environ.get("UPDATE_GOLDEN") == "1":
        golden_path.write_text(actual, encoding="utf-8")
        return

    if not golden_path.is_file():
        raise AssertionError(
            f"Golden file missing: {golden_path}. "
            "Run with UPDATE_GOLDEN=1 to create it."
        )

    expected = golden_path.read_text(encoding="utf-8")
    assert actual == expected, (
        f"Golden mismatch: {golden_path}. "
        "Run with UPDATE_GOLDEN=1 to update after intentional change."
    )
