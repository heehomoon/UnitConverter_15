# Report 05 — `/red-skeleton` 전체 ready RED (Logic · UI)

| 항목 | 내용 |
|------|------|
| **프로젝트** | UnitConverter_15 |
| **세션** | 채팅 전체 — Part E (나머지 RED 스켈레톤 일괄 + Export) |
| **날짜** | 2026-06-05 |

## Part E 요약

Report 04에서 D-CNV-01만 작성된 상태에서, **`ready` RED ID 10건**을 D-CNV-01과 동일 규칙으로 일괄 RED 스켈레톤 작성했다. Logic Track 4건 + UI Track 6건. `tests/` 전체 **11 failed** (기대된 RED). `blocked` 3건은 제외. `src/**` 미수정.

> **미수행:** GREEN 구현 · REFACTOR · blocked RED (U-FMT-01, D-REG-01, D-CFG-01)

---

## 1. 세션 작업 목록

| # | 프롬프트 | 결과 |
|---|----------|------|
| 1 | 다른 테스트들에 대해서도 동일하게 진행 | RED 스켈레톤 10건 + conftest 확장, pytest 11 failed |
| 2 | Report · Export Transcript (본 요청) | `Report/05-…`, `prompting/05-…`, README 갱신 |

---

## 2. Report 01~04와의 관계

| Report | 범위 | 본 세션과의 연결 |
|--------|------|------------------|
| **01** | Harness · PRD · rules · Skill · Command | ECB·TDD 절차 — Layer/Track 기준 |
| **02** | TEST_PLAN Dual-Track RED 재설계 | RED ID·파일명·Given/Then **정본** |
| **03** | `/red-test-plan` D-CNV-01 · U-IN-04 | RED 설계표 (코드 미작성) |
| **04** | `/red-skeleton` D-CNV-01 | 첫 RED 스켈레톤·conftest 초판 |
| **05** | 본 세션 | **나머지 ready RED 전부** 스켈레톤 완료 |

**문서 체인 (변경 없음):**

```text
docs/PRD.md → docs/TEST_PLAN.md → tests/** → src/**
```

---

## 3. RED 스켈레톤 전체 현황 (`ready` 11건)

### Logic Track — entity / control

| RED ID | Layer | Req | TC | 파일 | 함수 |
|--------|-------|-----|-----|------|------|
| D-CNV-01 | entity | FR-02 | TC-FR-02 | `tests/entity/test_d_cnv_01.py` | `test_d_cnv_01_feet_to_meter` |
| D-CNV-02 | entity | FR-02 | TC-FR-02 | `tests/entity/test_d_cnv_02.py` | `test_d_cnv_02_meter_to_feet` |
| D-CNV-03 | entity | FR-02 | TC-FR-02 | `tests/entity/test_d_cnv_03.py` | `test_d_cnv_03_feet_to_yard_via_meter` |
| D-NFR-01 | entity | NFR-01 | TC-NFR-01 | `tests/entity/test_d_nfr_01.py` | `test_d_nfr_01_inch_register_only` |
| D-NFR-02 | control | NFR-02 | TC-NFR-02 | `tests/control/test_d_nfr_02.py` | `test_d_nfr_02_module_separation` |

### UI Track — boundary

| RED ID | Layer | Req | TC | 파일 | 함수 |
|--------|-------|-----|-----|------|------|
| U-IN-01 | boundary | FR-05 | TC-FR-05 | `tests/boundary/test_u_in_01.py` | `test_u_in_01_empty_input` |
| U-IN-02 | boundary | FR-05 | TC-FR-05 | `tests/boundary/test_u_in_02.py` | `test_u_in_02_missing_colon` |
| U-IN-03 | boundary | FR-04 | TC-FR-04 | `tests/boundary/test_u_in_03.py` | `test_u_in_03_negative_value` |
| U-IN-04 | boundary | FR-01 | TC-FR-01 | `tests/boundary/test_u_in_04.py` | `test_u_in_04_parse_meter_input` |
| U-IN-05 | boundary | FR-03 | TC-FR-03 | `tests/boundary/test_u_in_05.py` | `test_u_in_05_unregistered_unit` |
| U-OUT-01 | boundary | FR-02 | TC-FR-02 | `tests/boundary/test_u_out_01.py` | `test_u_out_01_table_output` |

### blocked — 미작성

| RED ID | 상태 | 사유 |
|--------|------|------|
| U-FMT-01 | blocked | P1 · EXT-03 |
| D-REG-01 | blocked | P1 · EXT-02 |
| D-CFG-01 | blocked | P1 · EXT-01 |

---

## 4. conftest 픽스처 (`tests/conftest.py`)

| 픽스처 | 값 | 용도 |
|--------|-----|------|
| `unit_ratios` | meter=1.0, feet=3.28084, yard=1.09361 | Logic entity (D-CNV-*, D-NFR-01) |
| `inch_meter_ratio` | 0.0254 | D-NFR-01 (OCP inch 등록) |
| `valid_meter_input` | `"meter:2.5"` | U-IN-04, U-OUT-01 |
| `valid_feet_input` | `"feet:1"` | 후속 UI 테스트 대비 |
| `empty_input` | `""` | U-IN-01 |
| `missing_colon_input` | `"meter"` | U-IN-02 |
| `negative_input` | `"meter:-1"` | U-IN-03 |
| `unregistered_input` | `"cubit:1"` | U-IN-05 |

> 변환·파싱 로직 **없음** — 데이터·문자열만.

---

## 5. RED 스켈레톤 규칙 준수 (전건)

| 규칙 | 준수 |
|------|------|
| AAA 주석 (Given / When / Then) | ✅ 11건 |
| Then = `pytest.fail("RED: … — 구현 없음, 의도적 실패")` | ✅ 11건 |
| assert / skip / xfail / 통과 더미 금지 | ✅ |
| `src/` 수정 금지 | ✅ |
| GREEN / REFACTOR 금지 | ✅ |
| Logic Track — Domain Mock 금지 | ✅ |
| UI Track — boundary 입력 문자열 픽스처 | ✅ |

---

## 6. pytest 실행 결과

| 항목 | 값 |
|------|-----|
| 명령 | `python -m pytest tests/ -v` |
| collected | **11** |
| 결과 | **11 failed** (기대된 RED) |
| passed | 0 |

### FAIL 요약 (RED ID별)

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

---

## 7. 본 세션 신규·변경 파일 (`tests/`만)

| 파일 | 상태 |
|------|------|
| `tests/conftest.py` | **확장** (boundary·NFR 픽스처 추가) |
| `tests/entity/test_d_cnv_02.py` | 신규 |
| `tests/entity/test_d_cnv_03.py` | 신규 |
| `tests/entity/test_d_nfr_01.py` | 신규 |
| `tests/control/test_d_nfr_02.py` | 신규 |
| `tests/boundary/test_u_in_01.py` | 신규 |
| `tests/boundary/test_u_in_02.py` | 신규 |
| `tests/boundary/test_u_in_03.py` | 신규 |
| `tests/boundary/test_u_in_04.py` | 신규 |
| `tests/boundary/test_u_in_05.py` | 신규 |
| `tests/boundary/test_u_out_01.py` | 신규 |

> D-CNV-01 (`test_d_cnv_01.py`)은 Report 04에서 작성 — 본 세션 변경 없음.

---

## 8. 핵심 결정

| # | 결정 |
|---|------|
| 1 | `ready` RED ID **전건** D-CNV-01과 동일 스켈레톤 패턴 적용 |
| 2 | `blocked` 3건(U-FMT-01, D-REG-01, D-CFG-01) **제외** — TEST_PLAN 준수 |
| 3 | conftest **단일 파일** — Logic·UI 픽스처 통합, 비즈니스 로직 없음 |
| 4 | RED 묶음 **파일별 1 RED ID** — TEST_PLAN 파일명 1:1 유지 |
| 5 | P0 RED 스켈레톤 **완료** — GREEN은 TEST_PLAN 권장 순서(D-CNV-01→…) |

---

## 9. 산출물 · 연동

| 산출물 | 경로 |
|--------|------|
| Report 05 | `Report/05-red-skeleton-all-ready-red.md` (본 문서) |
| Transcript 05 | `prompting/05-unit-converter-red-skeleton-all-ready-red.md` |
| RED 테스트 11건 | `tests/**/test_*.py` |
| conftest | `tests/conftest.py` |
| 정본 (변경 없음) | `docs/PRD.md`, `docs/TEST_PLAN.md` |

---

## 10. 세션 마무리 점검

| 항목 | 결과 |
|------|------|
| ready RED 스켈레톤 | **11/11 완료** |
| pytest 의도적 실패 | **11 failed** 확인 |
| `src/**` | **미수정** |
| 잘 된 점 | TEST_PLAN·Report 02~04 정본과 파일명·RED ID·Given/Then 일관 |
| 부족 | GREEN 미착수 · blocked RED 3건 대기 |
| 다음 단계 | GREEN: D-CNV-01 (`src/entity/` `to_meter` 최소 구현) |

---

## 11. 다음 작업 (`docs/TEST_PLAN.md` 권장 순서)

1. **GREEN** — D-CNV-01 → D-CNV-02 → D-CNV-03  
2. **GREEN** — D-NFR-01 → D-NFR-02  
3. **GREEN** — U-IN-04 → U-IN-01~03, U-IN-05 → U-OUT-01  
4. P1 blocked 해소 후 — D-CFG-01 → D-REG-01 → U-FMT-01  

```text
Phase=GREEN, Layer=entity, Track=Logic, Req=FR-02, TC=TC-FR-02, RED ID=D-CNV-01
```
