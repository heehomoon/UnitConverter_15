import pytest


def test_d_cnv_03_feet_to_yard_via_meter(unit_ratios):
    # TC-FR-02 | FR-02 | RED ID=D-CNV-03 | Given 1 feet Then yard meter 경유 일치

    # Given: 1 feet와 기본 단위 비율
    # When: convert_all("feet", 1, unit_ratios) 호출
    # Then: yard 값이 meter 경유 변환(BR-02)과 일치

    pytest.fail("RED: D-CNV-03 — 구현 없음, 의도적 실패")
