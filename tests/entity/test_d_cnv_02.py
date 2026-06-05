import pytest

from entity.converter import convert_all


def test_d_cnv_02_meter_to_feet(unit_ratios):
    # TC-FR-02 | FR-02 | RED ID=D-CNV-02 | Given 2.5 meter Then feet≈8.20210

    # Given: 2.5 meter와 기본 단위 비율
    amount = 2.5
    unit = "meter"

    # When: convert_all("meter", 2.5, unit_ratios) 호출
    result = convert_all(unit, amount, unit_ratios)

    # Then: feet ≈ 8.20210 반환
    assert result["feet"] == pytest.approx(8.20210, rel=1e-4)
