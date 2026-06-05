import pytest


def test_d_nfr_02_module_separation():
    # TC-NFR-02 | NFR-02 | RED ID=D-NFR-02 | Given 코드베이스 Then ECB 모듈 분리

    # Given: src/boundary, src/control, src/entity 패키지
    # When: 모듈 구조 검사 (Parser/Registry/Converter/Formatter/ConfigLoader)
    # Then: 각 책임 분리, Converter가 stdin·print에 직접 의존하지 않음

    pytest.fail("RED: D-NFR-02 — 구현 없음, 의도적 실패")
