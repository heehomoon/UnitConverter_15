import pytest


def test_u_in_04_parse_meter_input(valid_meter_input):
    # TC-FR-01 | FR-01 | RED ID=U-IN-04 | Given meter:2.5 Then unit=meter value=2.5

    # Given: "meter:2.5" 입력
    # When: parse_input("meter:2.5") 호출
    # Then: unit="meter", value=2.5

    pytest.fail("RED: U-IN-04 — 구현 없음, 의도적 실패")
