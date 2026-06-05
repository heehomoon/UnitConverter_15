# Export Transcript — 11

| 항목 | 내용 |
|------|------|
| **번호** | 11 |
| **프로젝트** | UnitConverter_15 |
| **세션** | 현재 채팅창 전체 (PyQt6 GUI + 스모크 테스트 + Export) |
| **날짜** | 2026-06-05 |

---

## 세션 최종 산출물

| 산출물 | 경로 |
|--------|------|
| PyQt6 GUI | `src/boundary/gui/main_window.py`, `__main__.py` |
| 스모크 테스트 | `tests/smoke/test_pyqt_smoke.py` |
| Harness | `pyproject.toml` (PyQt6, pytest-qt, smoke marker) |
| Report | `Report/11-pyqt-smoke-tests.md` |
| Transcript | `prompting/11-…` (본 파일) |

> **주의:** TEST_PLAN **미갱신**. git commit **미수행**. 슬라이드 9건 GREEN **유지**.

---

## Prompt 1 — PyQt 스모크 테스트 구현

```
PyQT를 이용해서 스모킹 테스트를 할 수 있도록 구현해줘
```

### Agent 해석

「스모킹」→ **smoke test**(스모크 테스트): GUI 기동·기본 상호작용 최소 검증.

### Agent 수행

1. **`src/boundary/gui/main_window.py`**
   - `QLineEdit` 입력 (`unit:value`)
   - `QPushButton` 변환
   - `QTextEdit` 출력
   - `run_convert()` → `format_table` / parser 예외 처리

2. **`src/boundary/gui/__main__.py`**
   - `python -m boundary.gui` 실행

3. **`tests/smoke/test_pyqt_smoke.py`**
   - pytest-qt `qtbot` fixture
   - `@pytest.mark.smoke` 3건

4. **`pyproject.toml`**
   - dev: `PyQt6>=6.6`, `pytest-qt>=4.4`
   - marker: `smoke`

### Harness 이슈 · 해결

| 이슈 | 조치 |
|------|------|
| Windows `show()` + `mouseClick` COM 경고 | `run_convert()` 직접 호출로 스모크 단순화 |
| headless CI | `QT_QPA_PLATFORM=offscreen` 문서화 |

### pytest

```bash
pip install PyQt6 pytest-qt
python -m pytest tests/smoke/ -v -m smoke
# 3 passed

python -m pytest -v
# 12 passed
```

### `MainWindow` (발췌)

```python
class MainWindow(QMainWindow):
    def run_convert(self) -> None:
        raw = self.input_field.text()
        try:
            text = format_table(raw, self._ratios)
        except (FormatError, NegativeValueError) as exc:
            text = str(exc)
        self.output_view.setPlainText(text)
```

### 스모크 테스트 (발췌)

```python
@pytest.mark.smoke
def test_smoke_convert_meter_shows_table(qtbot, unit_ratios):
    window = MainWindow(unit_ratios=unit_ratios)
    qtbot.addWidget(window)
    window.input_field.setText("meter:2.5")
    window.run_convert()
    output = window.output_view.toPlainText()
    assert len([l for l in output.splitlines() if l.strip()]) >= 3
```

---

## Prompt 2 — Report · Export Transcript

```
Report 폴더에 ... 정리 ... prompting 폴더에 Export Transcript
```

**결과:** `Report/11-pyqt-smoke-tests.md`, 본 Transcript, README 갱신.

---

## Report · Transcript 체인

| # | Report | Transcript | 범위 |
|---|--------|------------|------|
| 10 | `Report/10-…` | `prompting/10-…` | Golden Master U-OUT-01 |
| 11 | `Report/11-…` | 본 파일 | PyQt6 GUI + smoke 3건 |

---

## 테스트 현황 (세션 종료)

| 구분 | 수 | 결과 |
|------|-----|------|
| TEST_PLAN GREEN (슬라이드 9건) | 9 | PASS |
| PyQt smoke | 3 | PASS |
| **합계** | **12** | **PASS** |

---

## 다음 단계 (선택)

1. TEST_PLAN에 GUI/smoke RED ID 추가
2. REFACTOR — control orchestrator
3. GUI Golden snapshot (승인 게이트)

```bash
python -m boundary.gui
python -m pytest tests/smoke/ -v -m smoke
```
