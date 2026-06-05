# Report 03 — `/red-test-plan` RED 설계 (Logic · UI)

| 항목 | 내용 |
|------|------|
| **프로젝트** | UnitConverter_15 |
| **세션** | 채팅 전체 — Part C (`/red-test-plan` × 2 + Export) |
| **날짜** | 2026-06-05 |

## Part C 요약

Report 02에서 확정한 Dual-Track RED ID 체계를 바탕으로, **코드 없이** RED test plan만 2건 작성했다. Logic Track **D-CNV-01**, UI Track **U-IN-04** 각각 C2C 추적·RED 설계표·테스트 플랜·ECB 점검을 완료했으며, `/red-skeleton` 진입 준비 상태다.

> **미수행:** `tests/**`, `src/**` 파일 생성 · pytest 실행 · GREEN/REFACTOR

---

## 1. 세션 작업 목록

| # | 프롬프트 | 결과 |
|---|----------|------|
| 1 | `/red-test-plan` D-CNV-01 (entity / Logic) | 4절 RED 설계표 완성 |
| 2 | `/red-test-plan` U-IN-04 (boundary / UI) | 4절 RED 설계표 완성 |
| 3 | prompting Export Transcript | `prompting/03-…`, README 갱신 |
| 4 | Report 작성 (본 요청) | `Report/03-…` (본 문서) |

---

## 2. Report 01·02와의 관계

| Report | 범위 | 본 세션과의 연결 |
|--------|------|------------------|
| **01** | Harness · PRD · rules · Skill · Command | ECB 골격·AI Control — RED test plan의 Layer/Track 기준 |
| **02** | TEST_PLAN U-IN-* / D-CNV-* 재설계 | **D-CNV-01**, **U-IN-04** RED ID·파일명·Given/Then **정본** |
| **03** | 본 세션 | Report 02 정본을 **실행 가능한 RED 설계표**로 구체화 |

**문서 체인 (변경 없음):**

```text
docs/PRD.md → docs/TEST_PLAN.md → tests/** → src/**
```

---

## 3. Part A — D-CNV-01 (Logic / entity)

### TDD 선언

```text
Phase=RED, Layer=entity, Track=Logic, Req=FR-02, TC=TC-FR-02, RED ID=D-CNV-01
```

### C2C 추적

| 항목 | 내용 |
|------|------|
| Rule 1 · FR-02 | 입력 1건에 대해 지원·등록된 **모든 단위**로 변환 결과 제공 (`docs/PRD.md` §4.1) |
| D-CNV-01 범위 | BR-01 기준 **feet → meter** (`÷ 3.28084`) |
| Rule 2 · Canonical Test | **TC-FR-02** |
| Rule 3 · RED ID | **D-CNV-01** |
| Given / When / Then | `1 feet` → `to_meter(1, "feet")` → `≈ 0.3048` m |

### Track B RED 설계표

| RED ID | 대상 함수 | Given → Then | Invariant | Expected RED Failure |
| ------ | --------- | ------------ | --------- | -------------------- |
| D-CNV-01 | `to_meter` | `1 feet` → `≈ 0.3048` m | meter 기준; `pytest.approx(..., rel=1e-4)` | ImportError · AssertionError |

### 테스트 플랜

| 항목 | 값 |
|------|-----|
| 파일 | `tests/entity/test_d_cnv_01.py` |
| 함수 | `test_d_cnv_01_feet_to_meter` |
| conftest | `FEET_RATIO=3.28084`, `METER_RATIO=1.0` (데이터만) |
| import (예상) | `src.entity.converter.to_meter` |
| pytest | `python -m pytest tests/entity/test_d_cnv_01.py::test_d_cnv_01_feet_to_meter -v` |
| RED 묶음 | D-CNV-01만 (D-CNV-02, D-CNV-03 제외) |

### ECB · Mock

- Logic Track · entity · **Domain Mock 금지**
- boundary/control import · CLI I/O · Config/Formatter **금지**

---

## 4. Part B — U-IN-04 (UI / boundary)

### TDD 선언

```text
Phase=RED, Layer=boundary, Track=UI, Req=FR-01, TC=TC-FR-01, RED ID=U-IN-04
```

### C2C 추적

| 항목 | 내용 |
|------|------|
| Rule 1 · FR-01 | `단위:값` 파싱 — `meter:2.5` → `unit=meter`, `value=2.5` (`docs/PRD.md` §4.1) |
| U-IN-04 범위 | `{unit}:{value}` CLI 문자열 분리 |
| Rule 2 · Canonical Test | **TC-FR-01** |
| Rule 3 · RED ID | **U-IN-04** (TC-FR-01과 1:1) |
| Given / When / Then | `"meter:2.5"` → `parse_input(...)` → `unit="meter"`, `value=2.5` |

### Track A RED 설계표

| RED ID | 대상 함수 | Given → Then | Invariant | Expected RED Failure |
| ------ | --------- | ------------ | --------- | -------------------- |
| U-IN-04 | `parse_input` | `"meter:2.5"` → unit/value 분리 | `unit:value`, `split(':', 1)`, value=`float` | ImportError · AssertionError |

### 테스트 플랜

| 항목 | 값 |
|------|-----|
| 파일 | `tests/boundary/test_u_in_04.py` |
| 함수 | `test_u_in_04_parse_meter_input` |
| conftest | `valid_meter_input`, `valid_feet_input` (문자열만) |
| import (예상) | `src.boundary.parser.parse_input` |
| pytest | `python -m pytest tests/boundary/test_u_in_04.py::test_u_in_04_parse_meter_input -v` |
| RED 묶음 | U-IN-04만 (U-IN-01~03, U-IN-05 제외) |

### ECB · Mock

- UI Track · boundary · **CLI 입력 Mock 허용**
- Domain Mock · entity 변환 검증 **금지**
- boundary는 파싱만 — 변환 공식·비율 정의 **금지**

---

## 5. `/red-test-plan` 공통 템플릿 (확립)

본 세션에서 재사용 가능한 4절 구조를 확정했다.

| 절 | 내용 |
|----|------|
| 1. C2C 추적 | Rule 1(PRD) → Rule 2(TC-*) → Rule 3(RED ID) + Given/When/Then |
| 2. Track A/B RED 설계표 | 대상 함수 · Invariant · Expected RED Failure |
| 3. 테스트 플랜 | 파일 · 함수 · conftest · pytest · RED 묶음 범위 |
| 4. ECB · Mock 점검 | Track/Layer별 허용·금지 |

**Phase 종료 문구:** `/red-skeleton 으로 넘길 준비됐습니다.`

**공통 금지:** `src/**` 수정 · GREEN/REFACTOR · skip/xfail · assert 완화 · conftest에 비즈니스 로직

---

## 6. 핵심 결정

| # | 결정 |
|---|------|
| 1 | `/red-test-plan`은 **설계만** — 코드·pytest 없음 |
| 2 | RED 묶음은 **RED ID 1개씩** (다른 U-IN/D-CNV 동시 포함 금지) |
| 3 | conftest는 **데이터/문자열만** — 변환·파싱 로직 fixture 금지 |
| 4 | Logic 첫 구현 대상: **D-CNV-01** (`to_meter`) |
| 5 | UI 파싱 대상: **U-IN-04** (`parse_input`) — Logic Track P0 이후 또는 병행 설계 완료 |
| 6 | OQ-1 (D-CNV-02 5자리 vs PRD 4자리) — Report 02와 동일, **GREEN 전 통일** 유지 |

---

## 7. 테스트 주석 (예정)

```python
# TC-FR-02 | FR-02 | RED ID=D-CNV-01 | Given 1 feet Then meter≈0.3048
# TC-FR-01 | FR-01 | RED ID=U-IN-04 | Given meter:2.5 Then unit=meter value=2.5
```

---

## 8. 산출물 · 연동

| 산출물 | 경로 |
|--------|------|
| Report 03 | `Report/03-red-test-plan-d-cnv-01-u-in-04.md` (본 문서) |
| Transcript 03 | `prompting/03-unit-converter-red-test-plan-dual-track.md` |
| 정본 (변경 없음) | `docs/PRD.md`, `docs/TEST_PLAN.md` |

---

## 9. 세션 마무리 점검

| 항목 | 결과 |
|------|------|
| RED test plan | **완료** (D-CNV-01, U-IN-04) |
| 실패 pytest | **없음** (의도적 — `/red-skeleton` 전) |
| 잘 된 점 | C2C 추적·Track A/B 분리·ECB 점검·RED 묶음 범위 명확 |
| 부족 | `test_*.py` 스켈레톤·conftest·실제 ImportError 확인 |
| 다음 단계 | `/red-skeleton` → D-CNV-01 |

---

## 10. 다음 작업 (Report 02 순서 유지)

1. `/red-skeleton` — **D-CNV-01** (`tests/entity/test_d_cnv_01.py`)
2. `/red-skeleton` — D-CNV-02 → D-CNV-03
3. Logic Track 이후 — **U-IN-04** (`tests/boundary/test_u_in_04.py`) → U-IN-01~05 → U-OUT-01

```text
Phase=RED, Layer=entity, Track=Logic, Req=FR-02, TC=TC-FR-02, RED ID=D-CNV-01
```

`src/` 수정 금지 — RED 단계는 `tests/**`만.
