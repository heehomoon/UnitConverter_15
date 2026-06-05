# Report 04 — `/red-skeleton` D-CNV-01 (Logic · entity)

| 항목 | 내용 |
|------|------|
| **프로젝트** | UnitConverter_15 |
| **세션** | 채팅 전체 — Part D (`/red-skeleton` D-CNV-01 + Export) |
| **날짜** | 2026-06-05 |

## Part D 요약

Report 03에서 확정한 D-CNV-01 RED 설계표를 바탕으로, **Logic Track 첫 RED 스켈레톤**을 `tests/**`에 작성했다. `pytest.fail` 의도적 실패로 RED 상태를 확인했으며, `src/**`는 미수정.

> **미수행:** GREEN 구현 · REFACTOR · D-CNV-02/03 · U-IN-04 스켈레톤

---

## 1. 세션 작업 목록

| # | 프롬프트 | 결과 |
|---|----------|------|
| 1 | `/red-skeleton` D-CNV-01 (entity / Logic) | RED 스켈레톤·conftest·pytest 1 failed |
| 2 | Report · Export Transcript (본 요청) | `Report/04-…`, `prompting/04-…`, README 갱신 |

---

## 2. Report 01~03과의 관계

| Report | 범위 | 본 세션과의 연결 |
|--------|------|------------------|
| **01** | Harness · PRD · rules · Skill · Command | ECB 골격·TDD 절차 — 스켈레톤 Layer/Track 기준 |
| **02** | TEST_PLAN U-IN-* / D-CNV-* 재설계 | D-CNV-01 RED ID·파일명·Given/Then **정본** |
| **03** | `/red-test-plan` D-CNV-01 · U-IN-04 | RED 설계표·conftest 스펙 — **본 세션 입력** |
| **04** | 본 세션 | Report 03 설계를 **실제 테스트 파일**로 구현 |

**문서 체인 (변경 없음):**

```text
docs/PRD.md → docs/TEST_PLAN.md → tests/** → src/**
```

---

## 3. TDD 선언

```text
Phase=RED, Layer=entity, Track=Logic, Req=FR-02, TC=TC-FR-02, RED ID=D-CNV-01
```

---

## 4. D-CNV-01 RED 스켈레톤

### C2C 추적

| 항목 | 내용 |
|------|------|
| Rule 1 · FR-02 | 입력 1건에 대해 지원·등록된 모든 단위로 변환 결과 제공 (`docs/PRD.md` §4.1) |
| D-CNV-01 범위 | BR-01 기준 **feet → meter** (`÷ 3.28084`) |
| Rule 2 · Canonical Test | **TC-FR-02** |
| Rule 3 · RED ID | **D-CNV-01** |
| Given / When / Then | `1 feet` → `to_meter("feet", 1, unit_ratios)` → `≈ 0.3048` m |

### 산출 파일

| 파일 | 내용 |
|------|------|
| `tests/conftest.py` | `unit_ratios` 픽스처 — meter=1.0, feet=3.28084, yard=1.09361 (데이터만) |
| `tests/entity/test_d_cnv_01.py` | `test_d_cnv_01_feet_to_meter` — AAA 주석 + `pytest.fail` |

### RED 스켈레톤 규칙 준수

| 규칙 | 준수 |
|------|------|
| AAA 주석 (Given / When / Then) | ✅ |
| Then = `pytest.fail("RED: D-CNV-01 — 구현 없음, 의도적 실패")` 한 줄만 | ✅ |
| assert 본문 금지 | ✅ |
| skip / xfail / 통과 더미 금지 | ✅ |
| `src/` 수정 금지 | ✅ |
| GREEN / REFACTOR 금지 | ✅ |
| Logic Track — Domain Mock 금지 | ✅ |
| conftest 변환 로직 없음 | ✅ |

### 테스트 본문 (요약)

```python
def test_d_cnv_01_feet_to_meter(unit_ratios):
    # TC-FR-02 | FR-02 | RED ID=D-CNV-01 | Given 1 feet Then meter≈0.3048

    # Given: 1 feet와 기본 단위 비율
    # When: to_meter("feet", 1, unit_ratios) 호출
    # Then: 약 0.3048 meter 반환

    pytest.fail("RED: D-CNV-01 — 구현 없음, 의도적 실패")
```

---

## 5. pytest 실행 결과

| 항목 | 값 |
|------|-----|
| 명령 | `python -m pytest tests/entity/test_d_cnv_01.py::test_d_cnv_01_feet_to_meter -v` |
| 결과 | **1 failed** (기대된 RED) |
| FAIL 요약 | `Failed: RED: D-CNV-01 — 구현 없음, 의도적 실패` |

---

## 6. ECB · Mock 점검

- Logic Track · entity · **Domain Mock 금지**
- boundary/control import · CLI I/O · Config/Formatter **금지**
- `to_meter` import·호출 **미포함** (스켈레톤 단계 — GREEN에서 연결)

---

## 7. 핵심 결정

| # | 결정 |
|---|------|
| 1 | `/red-skeleton`은 **tests/** 만 수정 — `src/**` 비즈니스 구현 없음 |
| 2 | RED 묶음 **D-CNV-01 단독** (D-CNV-02, D-CNV-03 동시 포함 금지) |
| 3 | conftest `unit_ratios`는 **비율 dict만** — yard 포함(후속 D-CNV-03 대비), 변환 로직 없음 |
| 4 | When 주석 시그니처: `to_meter("feet", 1, unit_ratios)` (Report 03 설계표·프롬프트 템플릿 기준) |
| 5 | Logic Track **첫 실행 가능 RED** — ImportError 대신 의도적 `pytest.fail` 확인 |

---

## 8. 산출물 · 연동

| 산출물 | 경로 |
|--------|------|
| Report 04 | `Report/04-red-skeleton-d-cnv-01.md` (본 문서) |
| Transcript 04 | `prompting/04-unit-converter-red-skeleton-d-cnv-01.md` |
| RED 테스트 | `tests/entity/test_d_cnv_01.py` |
| conftest | `tests/conftest.py` |
| 정본 (변경 없음) | `docs/PRD.md`, `docs/TEST_PLAN.md` |

---

## 9. 세션 마무리 점검

| 항목 | 결과 |
|------|------|
| RED 스켈레톤 D-CNV-01 | **완료** |
| pytest 의도적 실패 | **확인** (1 failed) |
| `src/**` | **미수정** |
| 잘 된 점 | Report 03 설계표 → 파일·픽스처·pytest까지 C2C 일관 |
| 부족 | `to_meter` import/AssertionError RED — GREEN 단계에서 연결 |
| 다음 단계 | GREEN: `src/entity/` `to_meter` 최소 구현 |

---

## 10. 다음 작업 (Report 02·03 순서 유지)

1. **GREEN** — D-CNV-01 (`src/entity/converter.to_meter` 최소 구현)
2. `/red-skeleton` — D-CNV-02 → D-CNV-03
3. Logic Track 이후 — **U-IN-04** (`tests/boundary/test_u_in_04.py`) → U-IN-01~05 → U-OUT-01

```text
Phase=GREEN, Layer=entity, Track=Logic, Req=FR-02, TC=TC-FR-02, RED ID=D-CNV-01
```
