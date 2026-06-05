# Report 13 — Safe REFACTOR · Duplicated Code SSOT 수렴

| 항목 | 내용 |
|------|------|
| **프로젝트** | UnitConverter_15 |
| **세션** | 채팅 전체 — Part M (Report 12 스멜 리뷰 후 REFACTOR 3회 + Export) |
| **날짜** | 2026-06-05 |

## Part M 요약

Report 12에서 식별한 **Duplicated Code** 스멜을 Change Budget 안에서 **3단계**로 해소했다. entity 변환 helper 추출 → GUI `default_unit_ratios` SSOT 위임 → `conftest.unit_ratios` SSOT 위임. 전 단계 `python -m pytest tests/ -v` **12 passed**, Golden **matched**. public API·기대값·Golden **불변**.

> **미수행:** `register()` docstring (P2 후보) · TEST_PLAN `refactor` 갱신 · git commit

---

## 1. 세션 작업 목록

| # | 프롬프트 | 결과 |
|---|----------|------|
| 1 | (이전 턴) Report 12 · prompting 12 Export | 스멜 리뷰 문서화 |
| 2 | Phase=refactor · entity · Logic — 안전 리팩터 (Duplicated Code) | `converter.py` · `registry.py` helper 2개 |
| 3 | 다음 리팩터 후보 (GUI `default_unit_ratios`) | `main_window.py` + `conftest` 격리 |
| 4 | 다음 리팩터 후보 (`conftest.unit_ratios`) | `unit_ratios` → `get_ratios()` |
| 5 | Report · Export Transcript (본 요청) | `Report/13-…`, `prompting/13-…` |

---

## 2. Report 12와의 관계

| Report | 범위 | 본 세션 |
|--------|------|---------|
| **12** | REFACTOR **전** 스멜 리뷰 · 후보 정의 | **입력** — P1 Duplicated Code 후보 목록 |
| **13** | 본 세션 | Report 12 후보 **실행** (구현) |

---

## 3. REFACTOR 1 — entity Layer (Logic)

| 항목 | 내용 |
|------|------|
| **스멜** | Duplicated Code — 비율 접근·역변환 반복 |
| **파일** | `src/entity/converter.py`, `src/entity/registry.py` |
| **extract** | `_units_per_meter`, `_units_per_meter_from_meters_per_unit` |

### 변경 요약

- `to_meter` / `from_meter`: `unit_ratios[unit]` → `_units_per_meter()` 통합
- `register`: `1.0 / meters_per_unit` → `_units_per_meter_from_meters_per_unit()` 추출
- `convert_all`: 내부 변수 `meters` → `meter_value`
- public API (`to_meter`, `from_meter`, `convert_all`, `get_ratios`, `register`, `reset_registry`) **불변**

### pytest

```bash
python -m pytest tests/entity -v   # 4 passed
python -m pytest tests/ -v         # 12 passed
python -m pytest tests/boundary/test_u_out_01.py -v  # Golden matched
```

---

## 4. REFACTOR 2 — boundary GUI + tests 격리

| 항목 | 내용 |
|------|------|
| **스멜** | Duplicated Code — GUI 기본 비율 하드코딩 |
| **파일** | `src/boundary/gui/main_window.py`, `tests/conftest.py` |

### 변경 요약

- `default_unit_ratios()` → `return get_ratios()` (export·시그니처 유지)
- 미사용 `Qt` import 제거
- `conftest`: `_isolate_registry` autouse fixture (`reset_registry` 전후)

### pytest

```bash
python -m pytest tests/ -v         # 12 passed
python -m pytest tests/smoke/ -v -m smoke  # 3 passed
# Golden matched
```

---

## 5. REFACTOR 3 — conftest SSOT 정렬

| 항목 | 내용 |
|------|------|
| **스멜** | Duplicated Code — `unit_ratios` fixture 하드코딩 잔존 |
| **파일** | `tests/conftest.py` |

### 변경 요약

```python
@pytest.fixture
def unit_ratios():
    return get_ratios()
```

- `_isolate_registry` autouse로 테스트마다 registry 초기화 → Logic Track 격리 유지
- `get_ratios()` 복사본 반환 → fixture 변이가 registry에 누수되지 않음

### pytest

```bash
python -m pytest tests/entity -v   # 4 passed
python -m pytest tests/ -v         # 12 passed
# Golden matched
```

---

## 6. 비율 SSOT 최종 상태

| 위치 | Before | After |
|------|--------|-------|
| `entity/registry.py:_DEFAULT_RATIOS` | SSOT | **SSOT (유일한 정의)** |
| `boundary/gui/main_window.py` | 하드코딩 dict | `get_ratios()` 위임 ✅ |
| `tests/conftest.py:unit_ratios` | 하드코딩 dict | `get_ratios()` 위임 ✅ |

Report 12 P1 **Duplicated Code (비율 3중복)** — **해소 완료**.

---

## 7. pytest 최종

```bash
python -m pytest tests/ -v
# 12 passed
```

| Layer | 결과 |
|-------|------|
| boundary | 4 passed |
| control | 1 passed |
| entity | 4 passed |
| smoke | 3 passed |

Golden: `test_u_out_01_table_output` — **matched** (`UPDATE_GOLDEN` 없음)

---

## 8. 미수행 · 다음 후보

| # | 항목 |
|---|------|
| 1 | `register()` docstring — P2 Mysterious Name |
| 2 | ECB: `formatter` → control orchestrator (Budget 초과) |
| 3 | OQ-1: Golden `8.2021` vs D-CNV-02 `8.20210` 포맷 통일 |
| 4 | `docs/TEST_PLAN.md` 상태 `refactor` 갱신 |
| 5 | git commit |

---

## 9. 세션 마무리

| 항목 | 결과 |
|------|------|
| REFACTOR (Duplicated Code) | **3단계 완료** |
| 전체 pytest | **12 passed** |
| Golden | **matched** |
| public API | **불변** |
| git commit | **미수행** |

```text
Phase=REFACTOR, Layer=entity+boundary+tests — Duplicated Code SSOT 수렴 완료
```
