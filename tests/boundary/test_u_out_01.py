import sys
from pathlib import Path

_tests_root = Path(__file__).resolve().parents[1]
if str(_tests_root) not in sys.path:
    sys.path.insert(0, str(_tests_root))

from _approval import approve

from boundary.formatter import format_table


def test_u_out_01_table_output(valid_meter_input, unit_ratios):
    # TC-FR-02 | FR-02 | RED ID=U-OUT-01 | Given meter:2.5 Then 3줄+ table 출력

    # Given: "meter:2.5" 입력
    raw = valid_meter_input

    # When: format_table 또는 CLI table 출력 호출
    output = format_table(raw, unit_ratios)

    # Then: 3줄 이상 table 출력 (모든 등록 단위)
    lines = [line for line in output.splitlines() if line.strip()]
    assert len(lines) >= 3

    golden_path = _tests_root / "golden" / "u_out_01_meter_2_5_table.approved.txt"
    approve(output, golden_path)
