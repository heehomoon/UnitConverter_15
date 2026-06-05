# Export Transcript — 06

| 항목 | 내용 |
|------|------|
| **번호** | 06 |
| **프로젝트** | UnitConverter_15 |
| **세션** | 현재 채팅창 전체 (슬라이드 9건 범위 정렬 + 문서 동기화 + Export) |
| **날짜** | 2026-06-05 |

---

## 세션 최종 산출물

| 산출물 | 경로 |
|--------|------|
| tests 범위 축소·정렬 | 11→9건 (삭제 4, 추가 2) |
| conftest 정리 | `tests/conftest.py` |
| 운영 문서 동기화 | `docs/TEST_PLAN.md`, Skill, `.cursorrules` |
| Report | `Report/06-slide-red-scope-alignment.md` |
| Transcript | `prompting/06-…` (본 파일) |

> **주의:** GREEN/REFACTOR **미수행**. `src/**` **미수정**. Report/prompting 01~05 **역사 유지**.

---

## Prompt 1 — 슬라이드 표 범위로 tests 축소

```
위 표 이미지에 나온 것만 테스트 하면 돼
```

(첨부: Dual-Track RED 설계표 슬라이드 이미지 — Track A 4건 + Track B 5건)

### Agent 해석

Report 05의 11건 RED 스켈레톤을 슬라이드 **Dual-Track RED 설계표**와 1:1 정렬.

### 슬라이드 표 (정본)

**Track A — UI / Boundary**

| RED ID | Given | Then |
|--------|-------|------|
| U-IN-01 | `""` | 형식 오류 메시지 |
| U-IN-02 | `meter` (콜론 없음) | 형식 오류 |
| U-IN-03 | `meter:-1` | 음수 거부 |
| U-OUT-01 | `meter:2.5` | 3줄 이상 출력 (스켈레톤) |

**Track B — Domain / Logic**

| RED ID | 함수 | Given / Then |
|--------|------|--------------|
| D-CNV-01 | `to_meter` | 1 feet → 0.3048 m (±ε) |
| D-CNV-02 | `convert_all` | 2.5 m → 8.20210 ft (5자리) |
| D-CNV-03 | `convert_all` | feet→yard, meter 경유 일치 |
| D-REG-01 | `register` | cubit 0.4572 → 변환 가능 |
| D-CFG-01 | `load json` | 깨진 파일 → ConfigError |

### Agent 수행 — tests/ 삭제

| 파일 | RED ID | 사유 |
|------|--------|------|
| `tests/boundary/test_u_in_04.py` | U-IN-04 | 슬라이드 外 |
| `tests/boundary/test_u_in_05.py` | U-IN-05 | 슬라이드 外 |
| `tests/entity/test_d_nfr_01.py` | D-NFR-01 | 슬라이드 外 |
| `tests/control/test_d_nfr_02.py` | D-NFR-02 | 슬라이드 外 |

### Agent 수행 — tests/ 신규

**D-REG-01** — `tests/entity/test_d_reg_01.py`

```python
def test_d_reg_01_register_cubit(cubit_meter_ratio):
    # TC-EXT-02 | EXT-02 | RED ID=D-REG-01 | Given cubit 0.4572 Then 변환 가능

    # Given: cubit 단위(0.4572 meter) 등록 데이터
    # When: register("cubit", cubit_meter_ratio) 후 변환
    # Then: cubit 변환 가능

    pytest.fail("RED: D-REG-01 — 구현 없음, 의도적 실패")
```

**D-CFG-01** — `tests/control/test_d_cfg_01.py`

```python
def test_d_cfg_01_broken_json(broken_json_content):
    # TC-EXT-01 | EXT-01 | RED ID=D-CFG-01 | Given 깨진 json Then ConfigError

    # Given: 깨진 JSON 파일 내용
    # When: load(broken_json_content) 호출
    # Then: ConfigError 발생, 변환 없음

    pytest.fail("RED: D-CFG-01 — 구현 없음, 의도적 실패")
```

### conftest (`tests/conftest.py`)

```python
@pytest.fixture
def unit_ratios():
    return {"meter": 1.0, "feet": 3.28084, "yard": 1.09361}

@pytest.fixture
def cubit_meter_ratio():
    return 0.4572

@pytest.fixture
def valid_meter_input():
    return "meter:2.5"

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
def broken_json_content():
    return "{ invalid json"
```

제거: `inch_meter_ratio`, `valid_feet_input`, `unregistered_input`

### pytest 결과 (Prompt 1)

```bash
python -m pytest tests/ -v
```

```text
collected 9 items
9 failed in 0.05s
```

---

## Prompt 2 — 관련 파일 수정 필요 여부 검토

```
관련해서 다른 파일 들은 수정할 거 없는지 검토해줘
```

### 검토 결과

| 분류 | 파일 | 조치 |
|------|------|------|
| **수정 필요** | `docs/TEST_PLAN.md` | 슬라이드 9건·`red` 상태·범위外·순서 갱신 ✅ |
| **수정 필요** | `.cursor/skills/unit-converter-tdd/reference.md` | 9건 힌트 + 범위外 ✅ |
| **수정 필요** | `.cursor/skills/unit-converter-tdd/SKILL.md` | 예시·RED ID 목록 ✅ |
| **수정 필요** | `.cursorrules` | RED ID·파일 glob ✅ |
| **유지** | `Report/01`~`05`, `prompting/01`~`05` | 역사 스냅샷 |
| **유지** | `docs/PRD.md` | 전체 요구 정본 |
| **유지** | `src/**`, `pyproject.toml` | RED 단계 |

### TEST_PLAN 핵심 추가 (Prompt 2)

```text
세션 RED 범위 (슬라이드 설계표):
Track A: U-IN-01, U-IN-02, U-IN-03, U-OUT-01
Track B: D-CNV-01, D-CNV-02, D-CNV-03, D-REG-01, D-CFG-01
```

범위外: U-IN-04, U-IN-05, D-NFR-01, D-NFR-02, U-FMT-01

---

## Prompt 3 — Report · Export Transcript

```
Report 폴더에 현재 작성하고 있는 프롬프트 채팅창 전체 내용을 통해서 작업한 내용을 정리해서 01, 02 순서를 나타내는 이름을 붙여서 작성해주고,
prompting 폴더에  현재 작성하고 있는 프롬프트 채팅창 전체 내용을 Export Transcript를 해줘
```

**결과:** `Report/06-slide-red-scope-alignment.md`, `prompting/06-unit-converter-slide-red-scope-alignment.md`, `prompting/README.md` 갱신.

---

## 현재 tests/ 전체 (9건)

| # | RED ID | Track | Layer | 파일 |
|---|--------|-------|-------|------|
| 1 | D-CNV-01 | Logic | entity | `tests/entity/test_d_cnv_01.py` |
| 2 | D-CNV-02 | Logic | entity | `tests/entity/test_d_cnv_02.py` |
| 3 | D-CNV-03 | Logic | entity | `tests/entity/test_d_cnv_03.py` |
| 4 | D-REG-01 | Logic | entity | `tests/entity/test_d_reg_01.py` |
| 5 | D-CFG-01 | Logic | control | `tests/control/test_d_cfg_01.py` |
| 6 | U-IN-01 | UI | boundary | `tests/boundary/test_u_in_01.py` |
| 7 | U-IN-02 | UI | boundary | `tests/boundary/test_u_in_02.py` |
| 8 | U-IN-03 | UI | boundary | `tests/boundary/test_u_in_03.py` |
| 9 | U-OUT-01 | UI | boundary | `tests/boundary/test_u_out_01.py` |

---

## Report · Transcript 체인

| # | Report | Transcript | 범위 |
|---|--------|------------|------|
| 01 | `Report/01-…` | `prompting/01-…` | Harness · PRD · AI Control |
| 02 | `Report/02-…` | `prompting/02-…` | TEST_PLAN 재설계 |
| 03 | `Report/03-…` | `prompting/03-…` | RED test plan D-CNV-01 · U-IN-04 |
| 04 | `Report/04-…` | `prompting/04-…` | RED skeleton D-CNV-01 |
| 05 | `Report/05-…` | `prompting/05-…` | RED skeleton 11건 (→ 본 세션에서 9건으로 축소) |
| 06 | `Report/06-…` | 본 파일 | 슬라이드 9건 정렬 + 문서 동기화 |

---

## TDD RED 권장 순서 (슬라이드 9건)

1. D-CNV-01 → D-CNV-02 → D-CNV-03  
2. D-REG-01 → D-CFG-01  
3. U-IN-01 → U-IN-02 → U-IN-03  
4. U-OUT-01  

```text
Phase=GREEN, Layer=entity, Track=Logic, Req=FR-02, TC=TC-FR-02, RED ID=D-CNV-01
```

---

## 이전 Transcript와 관계

Report 05까지 **11건 RED**였으나, 본 세션에서 슬라이드 **9건**으로 확정. Report 05·Transcript 05는 **11건 시점의 역사**로 보존.
