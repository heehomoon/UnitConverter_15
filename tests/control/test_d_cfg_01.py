import pytest


def test_d_cfg_01_broken_json(broken_json_content):
    # TC-EXT-01 | EXT-01 | RED ID=D-CFG-01 | Given 깨진 json Then ConfigError

    # Given: 깨진 JSON 파일 내용
    # When: load(broken_json_content) 호출
    # Then: ConfigError 발생, 변환 없음

    pytest.fail("RED: D-CFG-01 — 구현 없음, 의도적 실패")
