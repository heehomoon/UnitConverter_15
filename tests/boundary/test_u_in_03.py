import pytest


def test_u_in_03_negative_value(negative_input):
    # TC-FR-04 | FR-04 | RED ID=U-IN-03 | Given meter:-1 Then reject no conversion

    # Given: 음수 값 입력 "meter:-1"
    # When: parse_input("meter:-1") 호출
    # Then: 음수 거부, 변환 없음

    pytest.fail("RED: U-IN-03 — 구현 없음, 의도적 실패")
