import pytest


def test_d_reg_01_register_cubit(cubit_meter_ratio):
    # TC-EXT-02 | EXT-02 | RED ID=D-REG-01 | Given cubit 0.4572 Then 변환 가능

    # Given: cubit 단위(0.4572 meter) 등록 데이터
    # When: register("cubit", cubit_meter_ratio) 후 변환
    # Then: cubit 변환 가능

    pytest.fail("RED: D-REG-01 — 구현 없음, 의도적 실패")
