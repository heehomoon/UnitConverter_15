import pytest


def test_u_out_01_table_output(valid_meter_input):
    # TC-FR-02 | FR-02 | RED ID=U-OUT-01 | Given meter:2.5 Then 3줄+ table 출력

    # Given: "meter:2.5" 입력
    # When: format_table 또는 CLI table 출력 호출
    # Then: 3줄 이상 table 출력 (모든 등록 단위)

    pytest.fail("RED: U-OUT-01 — 구현 없음, 의도적 실패")
