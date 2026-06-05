import pytest

from entity.registry import reset_registry


@pytest.fixture(autouse=True)
def _isolate_registry():
    reset_registry()
    yield
    reset_registry()


@pytest.fixture
def unit_ratios():
    return {
        "meter": 1.0,
        "feet": 3.28084,
        "yard": 1.09361,
    }


@pytest.fixture
def cubit_meter_ratio():
    return 0.4572


@pytest.fixture
def valid_meter_input():
    return "meter:2.5"


@pytest.fixture
def empty_input():
    return ""


@pytest.fixture
def missing_colon_input():
    return "meter"


@pytest.fixture
def negative_input():
    return "meter:-1"


@pytest.fixture
def broken_json_content():
    return "{ invalid json"
