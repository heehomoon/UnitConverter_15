# Report 08 — `/tdd-green` RED 보강 · D-CNV-01 GREEN 착수 (미완)

| 항목 | 내용 |
|------|------|
| **프로젝트** | UnitConverter_15 |
| **세션** | 채팅 전체 — Part H (GREEN Command 수정 + D-CNV-01 GREEN + Export) |
| **날짜** | 2026-06-05 |

## Part H 요약

Report 07의 `tdd-green.md`에서 **`pytest.fail` 스켈레톤 시 GREEN 중단** 규칙을 **RED 보강(스켈레톤 → AAA)** 으로 변경했다. 이어 D-CNV-01 GREEN을 실행해 RED 보강·`src/entity/converter.py` 최소 구현까지 진행했으나, **`tests/entity` ↔ `src/entity` import 충돌**로 pytest가 **ERROR** 상태에서 세션이 중단되었다.

> **미완:** D-CNV-01 PASS · import 경로 정렬 · TEST_PLAN 상태 `green` 갱신 · git commit

---

## 1. 세션 작업 목록

| # | 프롬프트 | 결과 |
|---|----------|------|
| 1 | `/tdd-green` D-CNV-01 (상세 지시) | `pytest.fail` 스켈레톤만 존재 → **GREEN 중단** (당시 Command 규칙) |
| 2 | GREEN Command 수정 — 스켈레톤 시 RED 보강 후 진행 | `tdd-green.md` 갱신 (RED 보강 § 추가) |
| 3 | 다시 실행해줘 | RED 보강 + `converter.py` 작성 → pytest **ERROR** (import) |
| 4 | Report · Export Transcript (본 요청) | `Report/08-…`, `prompting/08-…`, README 갱신 |

---

## 2. Report 01~07과의 관계

| Report | 범위 | 본 세션과의 연결 |
|--------|------|------------------|
| **06** | 슬라이드 RED 9건 스켈레톤 | D-CNV-01 입력 — `pytest.fail` only |
| **07** | `tdd-green.md` 최초 작성 | 본 세션에서 **RED 보강 규칙**으로 개정 |
| **08** | Part H — 본 세션 | 07 Command **RED 보강** + **첫 GREEN 착수·미완** |

---

## 3. GREEN Command 변경 (Report 07 → 08)

| 항목 | Report 07 (초版) | Report 08 (개정) |
|------|------------------|------------------|
| `pytest.fail` 스켈레톤 | GREEN **중단** → `/tdd-red` | **RED 보강** 후 계속 |
| `tests/**` 수정 | 전면 금지 | RED 보강 단계에서 **대상 TC만** 허용 |
| 절차 | 11단계 | **RED 보강** 포함 12단계 |
| 보고 | — | `RED 보강: yes / no` |

**RED 보강 흐름:**

```text
pytest.fail 감지 → AAA 교체 (tests, 대상 TC) → pytest 실패 확인 → src/** 최소 구현
```

---

## 4. D-CNV-01 GREEN 시도

### TDD 선언

```text
Phase=GREEN, Layer=entity, Track=Logic, Req=FR-02, TC=TC-FR-02, RED ID=D-CNV-01
```

### RED 보강: yes

| 항목 | 내용 |
|------|------|
| 파일 | `tests/entity/test_d_cnv_01.py` |
| 변경 | `pytest.fail` 제거 → Arrange/Act/Assert |
| import | `from entity.converter import to_meter` |
| assert | `pytest.approx(0.3048, rel=1e-4)` |

### 최소 구현 범위 (선언·실행)

| 파일 | 내용 |
|------|------|
| `src/entity/converter.py` | `to_meter(unit, value, unit_ratios)` — `value / unit_ratios[unit]` |

**의도적으로 미작성:** `constants.py`, `unit_converter.py`, `convert_all`, boundary/control

### 구현 규칙 준수

| 규칙 | 준수 |
|------|------|
| `unit_ratios` 사용 | ✅ |
| meter 기준 (`value / ratio`) | ✅ |
| `if unit == "feet"` 금지 | ✅ (dict lookup) |
| Domain Mock 금지 | ✅ |
| D-CNV-02/03·Config·Registration·Formatter | ✅ 미구현 |

---

## 5. pytest 결과

### GREEN 전 (스켈레톤)

```bash
python -m pytest tests/entity/test_d_cnv_01.py::test_d_cnv_01_feet_to_meter -v
```

| 결과 | 1 failed — `pytest.fail("RED: D-CNV-01 …")` |

### RED 보강 + 구현 후 (세션 종료 시점)

```bash
python -m pytest tests/entity/test_d_cnv_01.py::test_d_cnv_01_feet_to_meter -v
```

| 결과 | **ERROR** — collection 실패 |
| 메시지 | `ModuleNotFoundError: No module named 'entity.converter'` |
| 위치 | `tests/entity/test_d_cnv_01.py:3` |

### 수동 import 검증

```bash
python -c "import sys; sys.path.insert(0,'src'); from entity.converter import to_meter; ..."
```

| 결과 | **성공** — `≈0.3048` 반환 |

→ `src/entity/converter.py` 구현 자체는 유효. pytest 수집 시 **import 경로** 문제.

---

## 6. 미해결 — import 경로 충돌

| 원인 (추정) | `tests/entity/` 패키지명이 `src/entity/`와 **동일**하여 pytest import 시 `entity`가 tests 쪽으로 해석 |
| `pyproject.toml` | `pythonpath = ["src"]` |
| RED 보강 import | `from entity.converter import to_meter` |

**다음 GREEN 마무리 후보 (택1):**

1. `pyproject.toml` `pythonpath`에 project root 추가 + `from src.entity.converter import to_meter`
2. tests 디렉터리 Layer명 변경 (`tests/entity/` → `tests/entity_layer/` 등) — 범위 큼
3. conftest에서 import path 정렬 — Harness 변경

---

## 7. 변경 파일 요약

| 파일 | 변경 |
|------|------|
| `.cursor/commands/tdd-green.md` | RED 보강 §·절차·금지·보고 갱신 |
| `tests/entity/test_d_cnv_01.py` | RED 보강 — AAA + import |
| `src/entity/converter.py` | **신규** — `to_meter` |

**미변경:** `tests/**` (D-CNV-01 외), `docs/`, `src/boundary`, `src/control`

---

## 8. 세션 마무리 점검

| 항목 | 결과 |
|------|------|
| `tdd-green.md` RED 보강 규칙 | **완료** |
| D-CNV-01 RED 보강 | **완료** |
| `to_meter` 최소 구현 | **완료** (로직 검증됨) |
| D-CNV-01 pytest PASS | **미완** (import ERROR) |
| entity Layer 회귀 | **미실행** |
| git commit | **미수행** (지시 없음) |

---

## 9. 다음 단계

1. **import 경로 정렬** — `pyproject.toml` + 테스트 import 또는 Harness convention 확정
2. **`/tdd-green` D-CNV-01 재실행** — PASS + `tests/entity/test_d_cnv_01.py` 회귀
3. TEST_PLAN D-CNV-01 상태 → `green`
4. D-CNV-02 GREEN (권장 순서)

```text
Phase=GREEN, Layer=entity, Track=Logic, Req=FR-02, TC=TC-FR-02, RED ID=D-CNV-01
```
