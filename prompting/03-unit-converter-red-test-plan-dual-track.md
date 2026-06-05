# Export Transcript — 03

| 항목 | 내용 |
|------|------|
| **번호** | 03 |
| **프로젝트** | UnitConverter_15 |
| **세션** | 현재 채팅창 전체 (`/red-test-plan` × 2 + Export) |
| **날짜** | 2026-06-05 |

---

## 세션 최종 산출물

| 산출물 | 경로 |
|--------|------|
| D-CNV-01 RED 설계표 | 본 transcript § Prompt 1 응답 |
| U-IN-04 RED 설계표 | 본 transcript § Prompt 2 응답 |
| Transcript | `prompting/03-…` (본 파일) |

> **주의:** 본 세션은 **설계(RED test plan)만** 수행. `tests/**`, `src/**` 파일 **미생성**.

---

## Prompt 1 — `/red-test-plan` D-CNV-01 (Logic / entity)

```
/red-test-plan

Phase: red | Layer: entity | Track: Logic

이번 RED 묶음:
D-CNV-01 (TC-FR-02)

다음을 표로 작성해줘.
tests/·src/ 파일은 아직 만들지 마.

## 1. C2C 추적 (Rule 1~3)
## 2. Track B (D-*) RED 설계표
## 3. 테스트 플랜
## 4. ECB · Mock 점검

마지막 한 줄만 출력:
"/red-skeleton 으로 넘길 준비됐습니다."
```

**결과:** D-CNV-01 RED test plan 표 4절 완성. 파일·구현 없음.

### TDD 선언

```text
Phase=RED, Layer=entity, Track=Logic, Req=FR-02, TC=TC-FR-02, RED ID=D-CNV-01
```

### 1. C2C 추적 요약

| 항목 | 내용 |
|------|------|
| Rule 1 · FR-02 | 입력 1건에 대해 **지원·등록된 모든 단위**로 변환 결과 제공 (`docs/PRD.md` §4.1) |
| D-CNV-01 범위 | 길이 단위를 **meter 기준(BR-01)** 으로 정확 변환 — `1 feet → meter` = `÷ 3.28084` |
| Rule 2 · Canonical Test | **TC-FR-02** |
| Rule 3 · RED ID | **D-CNV-01** |
| To-Do | feet 값을 meter 값으로 변환하는 규칙 검증 |
| Given | `1` feet |
| When | `to_meter(1, "feet")` 호출 |
| Then | `≈ 0.3048` meter (`pytest.approx`, `rel=1e-4`) |

### 2. Track B RED 설계표

| RED ID | 대상 함수 | Given → Then | Invariant | Expected RED Failure |
| ------ | --------- | ------------ | --------- | -------------------- |
| **D-CNV-01** | `to_meter` | `1 feet` → `≈ 0.3048` m | meter 기준(BR-01); `pytest.approx(..., rel=1e-4)` | ImportError · AssertionError |

### 3. 테스트 플랜

| 항목 | 내용 |
|------|------|
| 파일 | `tests/entity/test_d_cnv_01.py` |
| 함수 | `test_d_cnv_01_feet_to_meter` |
| 주석 | `# TC-FR-02 \| FR-02 \| RED ID=D-CNV-01 \| Given 1 feet Then meter≈0.3048` |
| conftest | `FEET_RATIO = 3.28084`, `METER_RATIO = 1.0` (데이터만, 변환 로직 금지) |
| import (예상) | `from src.entity.converter import to_meter` |
| pytest | `python -m pytest tests/entity/test_d_cnv_01.py::test_d_cnv_01_feet_to_meter -v` |
| 범위 | D-CNV-01만 (D-CNV-02, D-CNV-03 제외) |

### 4. ECB · Mock 점검

- Logic Track · entity · Domain Mock 금지
- boundary/control import 금지 · CLI I/O 금지 · Config/Formatter 금지
- `src/**` 수정 · GREEN/REFACTOR · skip/xfail/assert 완화 **금지**

---

## Prompt 2 — `/red-test-plan` U-IN-04 (UI / boundary)

```
/red-test-plan

Phase: red | Layer: boundary | Track: UI

이번 RED 묶음:
U-IN-04 (TC-FR-01)

다음을 표로 작성해줘.
tests/·src/ 파일은 아직 만들지 마.

## 1. C2C 추적 (Rule 1~3)
## 2. Track A (U-*) RED 설계표
## 3. 테스트 플랜
## 4. ECB · Mock 점검

마지막 한 줄만 출력:
"/red-skeleton 으로 넘길 준비됐습니다."
```

**결과:** U-IN-04 RED test plan 표 4절 완성 (Ask mode). 파일·구현 없음.

### TDD 선언

```text
Phase=RED, Layer=boundary, Track=UI, Req=FR-01, TC=TC-FR-01, RED ID=U-IN-04
```

### 1. C2C 추적 요약

| 항목 | 내용 |
|------|------|
| Rule 1 · FR-01 | `단위:값` 입력 파싱. 예: `meter:2.5` → `unit=meter`, `value=2.5` (`docs/PRD.md` §4.1) |
| U-IN-04 범위 | 사용자는 `{unit}:{value}` 형식으로 입력 — CLI 문자열을 unit/value로 분리 |
| Rule 2 · Canonical Test | **TC-FR-01** |
| Rule 3 · RED ID | **U-IN-04** (TC-FR-01과 1:1) |
| To-Do | CLI 입력 문자열을 unit/value로 파싱 |
| Given | `"meter:2.5"` |
| When | `parse_input("meter:2.5")` 호출 |
| Then | `unit == "meter"`, `value == 2.5` |

### 2. Track A RED 설계표

| RED ID | 대상 함수 | Given → Then | Invariant | Expected RED Failure |
| ------ | --------- | ------------ | --------- | -------------------- |
| **U-IN-04** | `parse_input` | `"meter:2.5"` → `unit="meter"`, `value=2.5` | `unit:value` (`split(':', 1)`); value는 `float` | ImportError · AssertionError |

### 3. 테스트 플랜

| 항목 | 내용 |
|------|------|
| 파일 | `tests/boundary/test_u_in_04.py` |
| 함수 | `test_u_in_04_parse_meter_input` |
| 주석 | `# TC-FR-01 \| FR-01 \| RED ID=U-IN-04 \| Given meter:2.5 Then unit=meter value=2.5` |
| conftest | `valid_meter_input = "meter:2.5"`, `valid_feet_input = "feet:1"` (문자열만, 파싱 로직 금지) |
| import (예상) | `from src.boundary.parser import parse_input` |
| pytest | `python -m pytest tests/boundary/test_u_in_04.py::test_u_in_04_parse_meter_input -v` |
| 범위 | U-IN-04만 (U-IN-01~03, U-IN-05 제외) |

### 4. ECB · Mock 점검

- UI Track · boundary · CLI 입력 Mock 허용
- Domain Mock 금지 · entity 계산/변환 검증 금지
- boundary는 파싱만 — 변환 공식·비율 정의 금지
- `src/**` 수정 · GREEN/REFACTOR · skip/xfail/assert 완화 **금지**

---

## Prompt 3 — Export Transcript (본 요청)

```
prompting 폴더에 현재 작성하고 있는 프롬프트 채팅창 전체 내용을 Export Transcript를 해줘
```

**결과:** `prompting/03-unit-converter-red-test-plan-dual-track.md` (본 파일), `prompting/README.md` 목록 갱신.

---

## 핵심 결정 (본 세션)

| # | 결정 |
|---|------|
| 1 | `/red-test-plan`은 **코드 없이** C2C·RED 설계표·테스트 플랜·ECB 점검만 산출 |
| 2 | Logic 첫 RED 후보: **D-CNV-01** (`to_meter`, feet→meter) — `tests/entity/test_d_cnv_01.py` |
| 3 | UI 파싱 RED 후보: **U-IN-04** (`parse_input`, `meter:2.5`) — `tests/boundary/test_u_in_04.py` |
| 4 | RED 묶음은 **한 번에 하나의 RED ID**만 (다른 U-IN/D-CNV 제외) |
| 5 | conftest는 **데이터/문자열만** — 변환·파싱 로직 fixture 금지 |
| 6 | 다음 단계: `/red-skeleton`으로 실패 테스트 스켈레톤 작성 |

---

## RED test plan 공통 템플릿 (재사용)

각 `/red-test-plan` 응답은 아래 4절 구조를 따른다.

1. **C2C 추적** — Rule 1(PRD) → Rule 2(TC-*) → Rule 3(RED ID) + Given/When/Then
2. **Track A/B RED 설계표** — 대상 함수, Invariant, Expected RED Failure
3. **테스트 플랜** — 파일·함수·conftest·pytest 명령·RED 묶음 범위
4. **ECB · Mock 점검** — Track/Layer별 허용·금지

마지막 줄 고정:

```text
/red-skeleton 으로 넘길 준비됐습니다.
```

---

## TDD 선언 (본 세션 2건)

| RED ID | 선언 |
|--------|------|
| D-CNV-01 | `Phase=RED, Layer=entity, Track=Logic, Req=FR-02, TC=TC-FR-02, RED ID=D-CNV-01` |
| U-IN-04 | `Phase=RED, Layer=boundary, Track=UI, Req=FR-01, TC=TC-FR-01, RED ID=U-IN-04` |

## 테스트 주석 (본 세션)

```python
# TC-FR-02 | FR-02 | RED ID=D-CNV-01 | Given 1 feet Then meter≈0.3048
# TC-FR-01 | FR-01 | RED ID=U-IN-04 | Given meter:2.5 Then unit=meter value=2.5
```

---

## 이전 Transcript와 관계

| # | 파일 | 범위 |
|---|------|------|
| 01 | `prompting/01-…` | Mom Test, PRD v1.2, §13 아키텍처 |
| 02 | `prompting/02-…` | Harness, rules, Skill, Command, Dual-Track RED TEST_PLAN 재설계 |
| 03 | 본 파일 | `/red-test-plan` D-CNV-01 · U-IN-04 설계 (코드 미작성) |

## 다음 작업 (권장 순서, `docs/TEST_PLAN.md` 기준)

1. `/red-skeleton` — D-CNV-01 (`tests/entity/test_d_cnv_01.py`)
2. `/red-skeleton` — D-CNV-02 → D-CNV-03
3. Logic Track 이후 UI — U-IN-04 (`tests/boundary/test_u_in_04.py`) → U-IN-01~05 → U-OUT-01
