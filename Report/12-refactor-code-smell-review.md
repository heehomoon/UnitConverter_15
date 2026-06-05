# Report 12 — Refactor 진입 전 코드 스멜 리뷰

| 항목 | 내용 |
|------|------|
| **프로젝트** | UnitConverter_15 |
| **세션** | 채팅 전체 — Part L (REFACTOR 전 코드 스멜 리뷰 + Export) |
| **날짜** | 2026-06-05 |

## Part L 요약

Report 11까지 완료된 **GREEN 9건 + PyQt smoke 3건** 코드를 대상으로, REFACTOR 단계 진입 전 **코드 스멜 리뷰**를 수행했다. `src/`·`tests/` 정적 분석 기준 P0는 없으며, 1차 Refactor 타깃은 **기본 단위 비율 3중복**과 **registry 전역 상태 격리**로 확정했다. **코드·테스트·Golden·git 변경 없음** (리뷰만).

> **미수행:** 실제 Refactor 구현 · TEST_PLAN `refactor` 갱신 · git commit

---

## 1. 세션 작업 목록

| # | 프롬프트 | 결과 |
|---|----------|------|
| 1 | Refactor 단계 진입 전 코드 스멜 리뷰 (`src/`, `tests/`, Change Budget 준수) | P0~P2 스멜 표 · ECB 점검 · 후보 3건 · `/refactor-safe` 초안 |
| 2 | Report · Export Transcript (본 요청) | `Report/12-…`, `prompting/12-…`, README 갱신 |

---

## 2. Report 01~11과의 관계

| Report | 범위 | 본 세션 |
|--------|------|---------|
| **09~11** | GREEN 9건 · Golden · PyQt smoke | **입력** — 리뷰 대상 코드베이스 |
| **12** | 본 세션 | REFACTOR **전** 스멜 리뷰 (구현 없음) |

---

## 3. 전체 테스트 PASS 전제

| 항목 | 결과 |
|------|------|
| 기준 명령 | `python -m pytest tests/ -v` |
| Report 11 기록 | **12 passed** (GREEN 9 + smoke 3) |
| 본 세션 (Ask) | pytest 재실행 출력 미확보 — **PASS 가정** 하에 Refactor 리뷰 진행 |
| Refactor 진입 조건 | Agent 모드에서 pytest **12 passed** 재확인 후 착수 |

실패 시: **Refactor 금지**, 실패 TC 선해결.

---

## 4. ECB · Unit Converter 추가 점검

| 점검 | 판정 |
|------|------|
| entity → boundary/control import 없음 | PASS |
| boundary에 변환 공식 없음 (`convert_all` 위임) | PASS |
| control 과다 책임 없음 (`config_loader`만) | PASS |
| 변환 공식 단일 (`entity/converter.py`) | PASS |
| 1 meter = N unit 비율 의미 일관 | PASS |
| 단위별 if/else 분기 없음 (`src/`) | PASS |
| 오류 계층 (Format/Negative→boundary, Config→control) | PASS |
| Golden = 포맷 검증, 계산은 D-CNV-* 별도 | PASS |

**부분 위반:** 기본 비율 상수가 `registry` · `conftest` · `main_window.default_unit_ratios` **3곳** 중복.

---

## 5. 코드 스멜 요약 (P0 / P1 / P2)

### P0 — 없음

테스트 PASS 전제 하 Refactor를 막을 즉시 결함 없음.

### P1

| 스멜 | 위치 | Change Budget 내 후보 |
|------|------|----------------------|
| Duplicated Code | `registry._DEFAULT_RATIOS` · `conftest.unit_ratios` · `main_window.default_unit_ratios` | `default_unit_ratios()` → `get_ratios()` 위임 |
| Magic Number | 동일 3파일 (`3.28084`, `1.09361`) | registry SSOT 수렴 |
| ECB 위반 | `boundary/formatter.py` → `entity` 직접 | **Budget 초과** (orchestrator 신규) |
| Feature Envy | `format_table` 파싱+변환+포맷 오케스트레이션 | **Budget 초과** |
| 테스트 격리 | `register()` 후 `reset_registry()` 미사용 | `conftest` autouse fixture |

### P2

| 스멜 | 위치 | 비고 |
|------|------|------|
| ECB 약한 위반 | GUI `default_unit_ratios` | P1 후보 1과 동시 해소 |
| Mysterious Name | `register(meters_per_unit)` vs 내부 저장 의미 | docstring 추가 |
| Long Method | `MainWindow.__init__` ~30줄 | UI boilerplate — 보류 |
| 테스트 중복 | U-OUT-01 vs smoke 3줄+ | 의도적 분리 — 유지 |
| harness | `test_u_out_01.py` sys.path 삽입 | 선택적 |
| Dead import | `main_window.py` `Qt` 미사용 | 1줄 삭제 |
| OQ-1 포맷 불일치 | Golden `8.2021` vs D-CNV-02 `8.20210` | Golden 변경 필요 → **이번 Budget 제외** |

---

## 6. Change Budget 내 Refactor 후보 (1~3)

| # | 후보 | 파일 | 함수 | Budget |
|---|------|------|------|--------|
| 1 | **`default_unit_ratios()` → `get_ratios()` 위임** (권장 1순위) | `main_window.py` | 1 | 파일 1, 함수 1 |
| 2 | `reset_registry()` autouse fixture | `conftest.py` | 1 | 파일 1, 함수 1 |
| 3 | 미사용 `Qt` import 제거 | `main_window.py` | 0 | 파일 1 |

**Budget 초과 (다음 사이클):** control orchestrator · OQ-1 포맷 통일 · `format_table` 책임 분리

---

## 7. 가장 먼저 수행할 후보

**후보 1:** `default_unit_ratios()` → `entity.registry.get_ratios()` 위임  
— public API 유지, 기대값·Golden 불변, P1 중복·매직넘버 완화.

---

## 8. `/refactor-safe` 프롬프트 초안

Agent 모드에서 후보 1~3 순으로 실행. 전제: `python -m pytest tests/ -v` → 12 passed.

(상세: `prompting/12-unit-converter-refactor-code-smell-review.md` Prompt 1 참고)

---

## 9. 세션 마무리

| 항목 | 결과 |
|------|------|
| 코드 스멜 리뷰 | **완료** |
| src/tests 수정 | **없음** |
| Refactor 구현 | **미수행** |
| git commit | **미수행** |
| 다음 | Agent 모드 `/refactor-safe` 또는 TEST_PLAN `refactor` 갱신 |

```text
Phase=REFACTOR(준비), Layer=mixed — 스멜 리뷰만 완료, 구현 대기
```
