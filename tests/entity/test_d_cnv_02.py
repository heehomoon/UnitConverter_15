import pytest


def test_d_cnv_02_meter_to_feet(unit_ratios):
    # TC-FR-02 | FR-02 | RED ID=D-CNV-02 | Given 2.5 meter Then feet≈8.20210

    # Given: 2.5 meter와 기본 단위 비율
    # When: convert_all("meter", 2.5, unit_ratios) 호출
    # Then: feet ≈ 8.20210 반환

    pytest.fail("RED: D-CNV-02 — 구현 없음, 의도적 실패")
