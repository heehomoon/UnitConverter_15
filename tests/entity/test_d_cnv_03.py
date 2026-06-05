import pytest

from entity.converter import convert_all, to_meter


def test_d_cnv_03_feet_to_yard_via_meter(unit_ratios):
    # TC-FR-02 | FR-02 | RED ID=D-CNV-03 | Given 1 feet Then yard meter 경유 일치

    # Given: 1 feet와 기본 단위 비율
    amount = 1
    unit = "feet"

    # When: convert_all("feet", 1, unit_ratios) 호출
    result = convert_all(unit, amount, unit_ratios)

    # Then: yard 값이 meter 경유 변환(BR-02)과 일치
    meters = to_meter(unit, amount, unit_ratios)
    expected_yard = meters * unit_ratios["yard"]
    assert result["yard"] == pytest.approx(expected_yard, rel=1e-4)
