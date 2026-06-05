import pytest


def test_u_in_05_unregistered_unit(unregistered_input):
    # TC-FR-03 | FR-03 | RED ID=U-IN-05 | Given cubit:1 Then clear error no conversion

    # Given: 미등록 단위 입력 "cubit:1"
    # When: CLI 또는 validate 처리
    # Then: 명확한 오류, 변환 없음

    pytest.fail("RED: U-IN-05 — 구현 없음, 의도적 실패")
