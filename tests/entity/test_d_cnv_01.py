import pytest

from entity.converter import to_meter


def test_d_cnv_01_feet_to_meter(unit_ratios):
    # TC-FR-02 | FR-02 | RED ID=D-CNV-01 | Given 1 feet Then meter≈0.3048

    # Given: 1 feet와 기본 단위 비율
    amount = 1
    unit = "feet"

    # When: to_meter("feet", 1, unit_ratios) 호출
    result = to_meter(unit, amount, unit_ratios)

    # Then: 약 0.3048 meter 반환
    assert result == pytest.approx(0.3048, rel=1e-4)
