import pytest


@pytest.fixture
def unit_ratios():
    return {
        "meter": 1.0,
        "feet": 3.28084,
        "yard": 1.09361,
    }


@pytest.fixture
def inch_meter_ratio():
    return 0.0254


@pytest.fixture
def valid_meter_input():
    return "meter:2.5"


@pytest.fixture
def valid_feet_input():
    return "feet:1"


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
def unregistered_input():
    return "cubit:1"
