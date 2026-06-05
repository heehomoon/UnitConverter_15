import pytest

from boundary.parser import FormatError, parse_input


def test_u_in_02_missing_colon(missing_colon_input):
    # TC-FR-05 | FR-05 | RED ID=U-IN-02 | Given meter Then format error

    # Given: 콜론 없는 입력 "meter"
    raw = missing_colon_input

    # When: parse_input("meter") 호출
    # Then: 형식 오류, 변환 없음
    with pytest.raises(FormatError, match="형식 오류"):
        parse_input(raw)
