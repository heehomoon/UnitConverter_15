import pytest

from entity.converter import convert_all
from entity.registry import get_ratios, register


def test_d_reg_01_register_cubit(cubit_meter_ratio):
    # TC-EXT-02 | EXT-02 | RED ID=D-REG-01 | Given cubit 0.4572 Then 변환 가능

    # Given: cubit 단위(0.4572 meter) 등록 데이터
    register("cubit", cubit_meter_ratio)
    ratios = get_ratios()

    # When: register("cubit", cubit_meter_ratio) 후 변환
    result = convert_all("cubit", 1, ratios)

    # Then: cubit 변환 가능
    assert result["meter"] == pytest.approx(0.4572, rel=1e-4)
