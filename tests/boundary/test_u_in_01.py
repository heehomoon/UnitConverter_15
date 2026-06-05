import pytest


def test_u_in_01_empty_input(empty_input):
    # TC-FR-05 | FR-05 | RED ID=U-IN-01 | Given "" Then format error no conversion

    # Given: 빈 문자열 입력
    # When: parse_input("") 호출
    # Then: 형식 오류 메시지, 변환 없음

    pytest.fail("RED: U-IN-01 — 구현 없음, 의도적 실패")
