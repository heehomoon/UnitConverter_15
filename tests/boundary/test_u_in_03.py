import pytest

from boundary.parser import NegativeValueError, parse_input


def test_u_in_03_negative_value(negative_input):
    # TC-FR-04 | FR-04 | RED ID=U-IN-03 | Given meter:-1 Then reject no conversion

    # Given: 음수 값 입력 "meter:-1"
    raw = negative_input

    # When: parse_input("meter:-1") 호출
    # Then: 음수 거부, 변환 없음
    with pytest.raises(NegativeValueError, match="음수"):
        parse_input(raw)
