# Report 11 — PyQt6 GUI · 스모크 테스트

| 항목 | 내용 |
|------|------|
| **프로젝트** | UnitConverter_15 |
| **세션** | 채팅 전체 — Part K (PyQt6 GUI + pytest-qt 스모크 + Export) |
| **날짜** | 2026-06-05 |

## Part K 요약

Report 10까지 완료된 **CLI/boundary GREEN 9건** 위에, **PyQt6 GUI**(boundary)와 **pytest-qt 스모크 테스트** 3건을 추가했다. GUI는 기존 `formatter`·`parser`를 재사용하며 entity 변환 로직을 중복하지 않는다. `python -m pytest -v` **12 passed** (GREEN 9 + smoke 3).

> **미수행:** TEST_PLAN 갱신 · git commit · REFACTOR · E2E/Golden GUI

---

## 1. 세션 작업 목록

| # | 프롬프트 | 결과 |
|---|----------|------|
| 1 | PyQt를 이용해서 스모킹 테스트를 할 수 있도록 구현 | GUI + smoke 3건 |
| 2 | Report · Export Transcript (본 요청) | `Report/11-…`, `prompting/11-…`, README 갱신 |

---

## 2. Report 01~10과의 관계

| Report | 범위 | 본 세션 |
|--------|------|---------|
| **09~10** | GREEN 9건 · Golden U-OUT-01 | **입력** — domain/boundary 로직 |
| **11** | 본 세션 | **PyQt GUI** + 스모크 (TEST_PLAN 9건 **외** 확장) |

---

## 3. 구현 산출물

### boundary GUI (`src/boundary/gui/`)

| 파일 | 역할 |
|------|------|
| `main_window.py` | `MainWindow` — 입력·변환 버튼·출력 (`run_convert`) |
| `__init__.py` | public export |
| `__main__.py` | `python -m boundary.gui` 진입점 |

**ECB:** GUI → `format_table` / `parser` (boundary) → `converter` (entity). entity 직접 UI 없음.

### 스모크 테스트 (`tests/smoke/`)

| 파일 | 내용 |
|------|------|
| `test_pyqt_smoke.py` | `@pytest.mark.smoke` 3건 |

| 테스트 | 검증 |
|--------|------|
| `test_smoke_window_launches` | 창·위젯·objectName |
| `test_smoke_convert_meter_shows_table` | `meter:2.5` → 3줄+ · feet/yard |
| `test_smoke_format_error_shown` | `meter` → `형식 오류` |

### Harness (`pyproject.toml`)

| 추가 dev 의존성 | `PyQt6>=6.6`, `pytest-qt>=4.4` |
| pytest marker | `smoke: PyQt GUI smoke tests` |

---

## 4. pytest 결과

```bash
python -m pytest tests/smoke/ -v -m smoke
# 3 passed

python -m pytest -v
# 12 passed (GREEN 9 + smoke 3)
```

---

## 5. 실행 방법

```bash
pip install PyQt6 pytest-qt

# 스모크만
python -m pytest tests/smoke/ -v -m smoke

# GUI 수동 실행
python -m boundary.gui
```

CI/headless: `QT_QPA_PLATFORM=offscreen` 권장.

---

## 6. 설계 결정

| # | 결정 |
|---|------|
| 1 | **스모크**(smoke) — 창 기동·변환·오류 표시 최소 검증 (E2E 아님) |
| 2 | `qtbot.addWidget` + `run_convert()` — Windows `show()`/`mouseClick` COM 경고 회피 |
| 3 | TEST_PLAN 슬라이드 9건 **범위外** — GUI는 P1/확장 트랙 |
| 4 | Golden Master는 CLI U-OUT-01만 유지 — GUI snapshot **미도입** |

---

## 7. REFACTOR 후보 (미수행)

| # | 항목 |
|---|------|
| 1 | control orchestrator — boundary GUI→entity 직접 wiring 분리 |
| 2 | GUI Golden / snapshot (사용자 승인 게이트) |
| 3 | TEST_PLAN Track C (GUI) RED ID 정의 |
| 4 | `registry` 전역 상태 GUI 세션 격리 |

---

## 8. 세션 마무리

| 항목 | 결과 |
|------|------|
| PyQt6 GUI | **완료** |
| 스모크 3건 | **PASS** |
| 기존 GREEN 9건 | **유지 PASS** |
| git commit | **미수행** |

```text
python -m pytest -v  →  12 passed
```
