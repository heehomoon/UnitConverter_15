import pytest


def test_d_nfr_01_inch_register_only(unit_ratios, inch_meter_ratio):
    # TC-NFR-01 | NFR-01 | RED ID=D-NFR-01 | Given inch 등록 Then 변환 가능 converter 분기 무변경

    # Given: inch 단위(0.0254 meter) 등록과 기본 단위 비율
    # When: inch 등록 후 convert_all로 변환
    # Then: inch 포함 변환 가능, converter 분기 목록 무변경(OCP)

    pytest.fail("RED: D-NFR-01 — 구현 없음, 의도적 실패")
