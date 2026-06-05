import pytest

from control.config_loader import load
from control.errors import ConfigError


def test_d_cfg_01_broken_json(broken_json_content):
    # TC-EXT-01 | EXT-01 | RED ID=D-CFG-01 | Given 깨진 json Then ConfigError

    # Given: 깨진 JSON 파일 내용
    content = broken_json_content

    # When: load(broken_json_content) 호출
    # Then: ConfigError 발생, 변환 없음
    with pytest.raises(ConfigError):
        load(content)
