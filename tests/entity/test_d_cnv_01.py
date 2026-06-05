import pytest


def test_d_cnv_01_feet_to_meter(unit_ratios):
    # TC-FR-02 | FR-02 | RED ID=D-CNV-01 | Given 1 feet Then meter≈0.3048

    # Given: 1 feet와 기본 단위 비율
    # When: to_meter("feet", 1, unit_ratios) 호출
    # Then: 약 0.3048 meter 반환

    pytest.fail("RED: D-CNV-01 — 구현 없음, 의도적 실패")
