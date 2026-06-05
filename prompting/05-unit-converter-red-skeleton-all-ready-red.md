# Export Transcript — 05

| 항목 | 내용 |
|------|------|
| **번호** | 05 |
| **프로젝트** | UnitConverter_15 |
| **세션** | 현재 채팅창 전체 (나머지 RED 스켈레톤 일괄 + Export) |
| **날짜** | 2026-06-05 |

---

## 세션 최종 산출물

| 산출물 | 경로 |
|--------|------|
| RED 스켈레톤 10건 (신규) | `tests/entity/`, `tests/control/`, `tests/boundary/` |
| conftest 확장 | `tests/conftest.py` |
| Report | `Report/05-red-skeleton-all-ready-red.md` |
| Transcript | `prompting/05-…` (본 파일) |

> **주의:** 본 세션은 **RED 스켈레톤만** 수행. `src/**` **미수정**. GREEN/REFACTOR **미수행**. `blocked` 3건 **미작성**.

---

## Prompt 1 — 나머지 RED 스켈레톤 일괄 작성

```
다른 테스트들에 대해서도 동일하게 진행해줘
```

### Agent 해석

Report 04에서 D-CNV-01만 작성된 상태. `docs/TEST_PLAN.md`의 **`ready` RED ID 전건**에 D-CNV-01과 동일 규칙(`/red-skeleton` 패턴) 적용. `blocked`(U-FMT-01, D-REG-01, D-CFG-01) 제외.

### 참조 문서

- `docs/TEST_PLAN.md` — RED ID·파일명·Given/Then·상태
- `.cursor/skills/unit-converter-tdd/SKILL.md` — RED 절차
- `.cursor/skills/unit-converter-tdd/reference.md` — TC별 힌트
- `Report/02`, `Report/03`, `Report/04` — 정본·선행 작업

### RED 스켈레톤 공통 규칙 (D-CNV-01과 동일)

- AAA 주석: Given / When / Then
- Then = `pytest.fail("RED: {RED ID} — 구현 없음, 의도적 실패")` 한 줄만
- assert / skip / xfail / 통과 더미 금지
- `src/` 수정 · GREEN · REFACTOR 금지
- conftest — 데이터·문자열만, 변환·파싱 로직 없음
- Logic Track — Domain Mock 금지

---

### Logic Track — entity (4건, D-CNV-01 포함 5건)

#### D-CNV-02

```text
Phase=RED, Layer=entity, Track=Logic, Req=FR-02, TC=TC-FR-02, RED ID=D-CNV-02
```

```python
def test_d_cnv_02_meter_to_feet(unit_ratios):
    # TC-FR-02 | FR-02 | RED ID=D-CNV-02 | Given 2.5 meter Then feet≈8.20210

    # Given: 2.5 meter와 기본 단위 비율
    # When: convert_all("meter", 2.5, unit_ratios) 호출
    # Then: feet ≈ 8.20210 반환

    pytest.fail("RED: D-CNV-02 — 구현 없음, 의도적 실패")
```

#### D-CNV-03

```text
Phase=RED, Layer=entity, Track=Logic, Req=FR-02, TC=TC-FR-02, RED ID=D-CNV-03
```

```python
def test_d_cnv_03_feet_to_yard_via_meter(unit_ratios):
    # TC-FR-02 | FR-02 | RED ID=D-CNV-03 | Given 1 feet Then yard meter 경유 일치

    # Given: 1 feet와 기본 단위 비율
    # When: convert_all("feet", 1, unit_ratios) 호출
    # Then: yard 값이 meter 경유 변환(BR-02)과 일치

    pytest.fail("RED: D-CNV-03 — 구현 없음, 의도적 실패")
```

#### D-NFR-01

```text
Phase=RED, Layer=entity, Track=Logic, Req=NFR-01, TC=TC-NFR-01, RED ID=D-NFR-01
```

```python
def test_d_nfr_01_inch_register_only(unit_ratios, inch_meter_ratio):
    # TC-NFR-01 | NFR-01 | RED ID=D-NFR-01 | Given inch 등록 Then 변환 가능 converter 분기 무변경

    # Given: inch 단위(0.0254 meter) 등록과 기본 단위 비율
    # When: inch 등록 후 convert_all로 변환
    # Then: inch 포함 변환 가능, converter 분기 목록 무변경(OCP)

    pytest.fail("RED: D-NFR-01 — 구현 없음, 의도적 실패")
```

---

### Logic Track — control (1건)

#### D-NFR-02

```text
Phase=RED, Layer=control, Track=Logic, Req=NFR-02, TC=TC-NFR-02, RED ID=D-NFR-02
```

```python
def test_d_nfr_02_module_separation():
    # TC-NFR-02 | NFR-02 | RED ID=D-NFR-02 | Given 코드베이스 Then ECB 모듈 분리

    # Given: src/boundary, src/control, src/entity 패키지
    # When: 모듈 구조 검사 (Parser/Registry/Converter/Formatter/ConfigLoader)
    # Then: 각 책임 분리, Converter가 stdin·print에 직접 의존하지 않음

    pytest.fail("RED: D-NFR-02 — 구현 없음, 의도적 실패")
```

---

### UI Track — boundary (6건)

#### U-IN-01

```text
Phase=RED, Layer=boundary, Track=UI, Req=FR-05, TC=TC-FR-05, RED ID=U-IN-01
```

```python
def test_u_in_01_empty_input(empty_input):
    # TC-FR-05 | FR-05 | RED ID=U-IN-01 | Given "" Then format error no conversion

    # Given: 빈 문자열 입력
    # When: parse_input("") 호출
    # Then: 형식 오류 메시지, 변환 없음

    pytest.fail("RED: U-IN-01 — 구현 없음, 의도적 실패")
```

#### U-IN-02

```text
Phase=RED, Layer=boundary, Track=UI, Req=FR-05, TC=TC-FR-05, RED ID=U-IN-02
```

```python
def test_u_in_02_missing_colon(missing_colon_input):
    # TC-FR-05 | FR-05 | RED ID=U-IN-02 | Given meter Then format error

    # Given: 콜론 없는 입력 "meter"
    # When: parse_input("meter") 호출
    # Then: 형식 오류, 변환 없음

    pytest.fail("RED: U-IN-02 — 구현 없음, 의도적 실패")
```

#### U-IN-03

```text
Phase=RED, Layer=boundary, Track=UI, Req=FR-04, TC=TC-FR-04, RED ID=U-IN-03
```

```python
def test_u_in_03_negative_value(negative_input):
    # TC-FR-04 | FR-04 | RED ID=U-IN-03 | Given meter:-1 Then reject no conversion

    # Given: 음수 값 입력 "meter:-1"
    # When: parse_input("meter:-1") 호출
    # Then: 음수 거부, 변환 없음

    pytest.fail("RED: U-IN-03 — 구현 없음, 의도적 실패")
```

#### U-IN-04

```text
Phase=RED, Layer=boundary, Track=UI, Req=FR-01, TC=TC-FR-01, RED ID=U-IN-04
```

```python
def test_u_in_04_parse_meter_input(valid_meter_input):
    # TC-FR-01 | FR-01 | RED ID=U-IN-04 | Given meter:2.5 Then unit=meter value=2.5

    # Given: "meter:2.5" 입력
    # When: parse_input("meter:2.5") 호출
    # Then: unit="meter", value=2.5

    pytest.fail("RED: U-IN-04 — 구현 없음, 의도적 실패")
```

#### U-IN-05

```text
Phase=RED, Layer=boundary, Track=UI, Req=FR-03, TC=TC-FR-03, RED ID=U-IN-05
```

```python
def test_u_in_05_unregistered_unit(unregistered_input):
    # TC-FR-03 | FR-03 | RED ID=U-IN-05 | Given cubit:1 Then clear error no conversion

    # Given: 미등록 단위 입력 "cubit:1"
    # When: CLI 또는 validate 처리
    # Then: 명확한 오류, 변환 없음

    pytest.fail("RED: U-IN-05 — 구현 없음, 의도적 실패")
```

#### U-OUT-01

```text
Phase=RED, Layer=boundary, Track=UI, Req=FR-02, TC=TC-FR-02, RED ID=U-OUT-01
```

```python
def test_u_out_01_table_output(valid_meter_input):
    # TC-FR-02 | FR-02 | RED ID=U-OUT-01 | Given meter:2.5 Then 3줄+ table 출력

    # Given: "meter:2.5" 입력
    # When: format_table 또는 CLI table 출력 호출
    # Then: 3줄 이상 table 출력 (모든 등록 단위)

    pytest.fail("RED: U-OUT-01 — 구현 없음, 의도적 실패")
```

---

### conftest 확장 (`tests/conftest.py`)

```python
import pytest


@pytest.fixture
def unit_ratios():
    return {
        "meter": 1.0,
        "feet": 3.28084,
        "yard": 1.09361,
    }


@pytest.fixture
def inch_meter_ratio():
    return 0.0254


@pytest.fixture
def valid_meter_input():
    return "meter:2.5"


@pytest.fixture
def valid_feet_input():
    return "feet:1"


@pytest.fixture
def empty_input():
    return ""


@pytest.fixture
def missing_colon_input():
    return "meter"


@pytest.fixture
def negative_input():
    return "meter:-1"


@pytest.fixture
def unregistered_input():
    return "cubit:1"
```

---

### blocked — 미작성

| RED ID | TC | Req | 사유 |
|--------|-----|-----|------|
| U-FMT-01 | TC-EXT-03 | EXT-03 | TEST_PLAN `blocked` |
| D-REG-01 | TC-EXT-02 | EXT-02 | TEST_PLAN `blocked` |
| D-CFG-01 | TC-EXT-01 | EXT-01 | TEST_PLAN `blocked` |

---

### pytest 결과

```bash
python -m pytest tests/ -v
```

```text
collected 11 items
11 failed in 0.08s
```

| RED ID | FAIL 한 줄 |
|--------|------------|
| D-CNV-01 | `Failed: RED: D-CNV-01 — 구현 없음, 의도적 실패` |
| D-CNV-02 | `Failed: RED: D-CNV-02 — 구현 없음, 의도적 실패` |
| D-CNV-03 | `Failed: RED: D-CNV-03 — 구현 없음, 의도적 실패` |
| D-NFR-01 | `Failed: RED: D-NFR-01 — 구현 없음, 의도적 실패` |
| D-NFR-02 | `Failed: RED: D-NFR-02 — 구현 없음, 의도적 실패` |
| U-IN-01 | `Failed: RED: U-IN-01 — 구현 없음, 의도적 실패` |
| U-IN-02 | `Failed: RED: U-IN-02 — 구현 없음, 의도적 실패` |
| U-IN-03 | `Failed: RED: U-IN-03 — 구현 없음, 의도적 실패` |
| U-IN-04 | `Failed: RED: U-IN-04 — 구현 없음, 의도적 실패` |
| U-IN-05 | `Failed: RED: U-IN-05 — 구현 없음, 의도적 실패` |
| U-OUT-01 | `Failed: RED: U-OUT-01 — 구현 없음, 의도적 실패` |

### Agent 보고 (Prompt 1 응답 요약)

- `ready` RED 11건 전체 스켈레톤 완료 (본 세션 신규 10건 + D-CNV-01 기존 1건)
- `blocked` 3건 제외
- `tests/`만 수정, `src/` 미수정

---

## Prompt 2 — Report · Export Transcript

```
Report 폴더에 현재 작성하고 있는 프롬프트 채팅창 전체 내용을 통해서 작업한 내용을 정리해서 01, 02 순서를 나타내는 이름을 붙여서 작성해주고,
prompting 폴더에  현재 작성하고 있는 프롬프트 채팅창 전체 내용을 Export Transcript를 해줘
```

**결과:** `Report/05-red-skeleton-all-ready-red.md`, `prompting/05-unit-converter-red-skeleton-all-ready-red.md`, `prompting/README.md` 갱신.

---

## RED 스켈레톤 전체 목록 (ready 11건)

| # | RED ID | Track | Layer | 파일 |
|---|--------|-------|-------|------|
| 1 | D-CNV-01 | Logic | entity | `tests/entity/test_d_cnv_01.py` |
| 2 | D-CNV-02 | Logic | entity | `tests/entity/test_d_cnv_02.py` |
| 3 | D-CNV-03 | Logic | entity | `tests/entity/test_d_cnv_03.py` |
| 4 | D-NFR-01 | Logic | entity | `tests/entity/test_d_nfr_01.py` |
| 5 | D-NFR-02 | Logic | control | `tests/control/test_d_nfr_02.py` |
| 6 | U-IN-01 | UI | boundary | `tests/boundary/test_u_in_01.py` |
| 7 | U-IN-02 | UI | boundary | `tests/boundary/test_u_in_02.py` |
| 8 | U-IN-03 | UI | boundary | `tests/boundary/test_u_in_03.py` |
| 9 | U-IN-04 | UI | boundary | `tests/boundary/test_u_in_04.py` |
| 10 | U-IN-05 | UI | boundary | `tests/boundary/test_u_in_05.py` |
| 11 | U-OUT-01 | UI | boundary | `tests/boundary/test_u_out_01.py` |

---

## 이전 Transcript · Report와 관계

| # | Transcript | Report | 범위 |
|---|------------|--------|------|
| 01 | `prompting/01-…` | — | Mom Test, PRD, 아키텍처 |
| 02 | `prompting/02-…` | `Report/02-…` | Harness, TEST_PLAN 재설계 |
| 03 | `prompting/03-…` | `Report/03-…` | `/red-test-plan` D-CNV-01 · U-IN-04 |
| 04 | `prompting/04-…` | `Report/04-…` | `/red-skeleton` D-CNV-01 |
| 05 | 본 파일 | `Report/05-…` | `/red-skeleton` 나머지 ready RED 전건 |

---

## 다음 작업 (권장 순서, `docs/TEST_PLAN.md` 기준)

1. **GREEN** — D-CNV-01 (`src/entity/` `to_meter` 최소 구현)
2. **GREEN** — D-CNV-02 → D-CNV-03
3. **GREEN** — D-NFR-01 → D-NFR-02
4. **GREEN** — U-IN-04 → U-IN-01~03, U-IN-05 → U-OUT-01
5. P1 blocked 해소 후 — D-CFG-01 → D-REG-01 → U-FMT-01

```text
Phase=GREEN, Layer=entity, Track=Logic, Req=FR-02, TC=TC-FR-02, RED ID=D-CNV-01
```
