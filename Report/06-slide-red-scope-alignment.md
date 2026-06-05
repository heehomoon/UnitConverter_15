# Report 06 — 슬라이드 RED表 9건 범위 정렬 · 문서 동기화

| 항목 | 내용 |
|------|------|
| **프로젝트** | UnitConverter_15 |
| **세션** | 채팅 전체 — Part F (슬라이드 범위 축소 + 문서 검토·동기화 + Export) |
| **날짜** | 2026-06-05 |

## Part F 요약

Report 05의 **11건 RED 스켈레톤**을 슬라이드 **Dual-Track RED 설계표 9건**에 맞게 재정렬했다. 표外 4건 테스트 삭제, 표内 2건(D-REG-01, D-CFG-01) 스켈레톤 추가. 운영 문서 4건(`TEST_PLAN`, Skill, rules) 동기화. `pytest` **9 failed** (기대된 RED).

> **미수행:** GREEN · REFACTOR · PRD 본문 수정 · Report 01~05 역사 개정

---

## 1. 세션 작업 목록

| # | 프롬프트 | 결과 |
|---|----------|------|
| 1 | 위 표 이미지에 나온 것만 테스트 | tests 11→9건, conftest 정리, pytest 9 failed |
| 2 | 다른 파일 수정 필요 여부 검토 | 운영 문서 4건 동기화, Report/prompting은 역사로 유지 |
| 3 | Report · Export Transcript (본 요청) | `Report/06-…`, `prompting/06-…`, README 갱신 |

---

## 2. Report 01~05와의 관계

| Report | 범위 | 본 세션과의 연결 |
|--------|------|------------------|
| **01~03** | Harness · TEST_PLAN · RED test plan | ID 체계·Given/Then 정본 |
| **04** | D-CNV-01 스켈레톤 | 유지 |
| **05** | ready RED 11건 일괄 | **본 세션에서 슬라이드 9건으로 축소** |
| **06** | 본 세션 | 범위 확정 + 문서·tests 정합 |

**문서 체인:**

```text
docs/PRD.md → docs/TEST_PLAN.md (슬라이드 9건) → tests/** (9 files) → src/**
```

---

## 3. 슬라이드 Dual-Track RED表 (현재 정본)

### Track A — UI / Boundary (4건)

| RED ID | Given | Then | 파일 |
|--------|-------|------|------|
| U-IN-01 | `""` | 형식 오류 | `tests/boundary/test_u_in_01.py` |
| U-IN-02 | `meter` | 형식 오류 | `tests/boundary/test_u_in_02.py` |
| U-IN-03 | `meter:-1` | 음수 거부 | `tests/boundary/test_u_in_03.py` |
| U-OUT-01 | `meter:2.5` | 3줄+ 출력 | `tests/boundary/test_u_out_01.py` |

### Track B — Domain / Logic (5건)

| RED ID | 함수 | Given / Then | 파일 |
|--------|------|--------------|------|
| D-CNV-01 | `to_meter` | 1 feet → ≈0.3048 m | `tests/entity/test_d_cnv_01.py` |
| D-CNV-02 | `convert_all` | 2.5 m → feet ≈8.20210 | `tests/entity/test_d_cnv_02.py` |
| D-CNV-03 | `convert_all` | feet→yard, meter 경유 | `tests/entity/test_d_cnv_03.py` |
| D-REG-01 | `register` | cubit 0.4572 → 변환 가능 | `tests/entity/test_d_reg_01.py` |
| D-CFG-01 | `load json` | 깨진 파일 → ConfigError | `tests/control/test_d_cfg_01.py` |

---

## 4. Report 05 대비 변경

### tests/ 삭제 (슬라이드表 外)

| RED ID | 파일 | 사유 |
|--------|------|------|
| U-IN-04 | `tests/boundary/test_u_in_04.py` | 슬라이드 Track A에 없음 |
| U-IN-05 | `tests/boundary/test_u_in_05.py` | 슬라이드 Track A에 없음 |
| D-NFR-01 | `tests/entity/test_d_nfr_01.py` | 슬라이드 Track B에 없음 |
| D-NFR-02 | `tests/control/test_d_nfr_02.py` | 슬라이드 Track B에 없음 |

### tests/ 신규 (슬라이드表 内, Report 05에서 blocked였음)

| RED ID | 파일 |
|--------|------|
| D-REG-01 | `tests/entity/test_d_reg_01.py` |
| D-CFG-01 | `tests/control/test_d_cfg_01.py` |

### conftest 변경

| 변경 | 내용 |
|------|------|
| 추가 | `cubit_meter_ratio`, `broken_json_content` |
| 제거 | `inch_meter_ratio`, `valid_feet_input`, `unregistered_input` |

---

## 5. 운영 문서 동기화 (검토·수정 완료)

| 파일 | 변경 요약 |
|------|-----------|
| `docs/TEST_PLAN.md` | 슬라이드 9건 표, 상태 `red`, 범위外 섹션, 권장 순서 갱신 |
| `.cursor/skills/unit-converter-tdd/reference.md` | 9건 힌트 + 범위外 목록 |
| `.cursor/skills/unit-converter-tdd/SKILL.md` | Track 예시·RED ID 목록 슬라이드 기준 |
| `.cursorrules` | RED ID·파일 glob·blocked 문구 갱신 |

### 수정하지 않음 (의도적)

| 파일 | 이유 |
|------|------|
| `Report/01`~`05`, `prompting/01`~`05` | 세션 역사 스냅샷 |
| `docs/PRD.md` | 전체 요구사항 정본 (RED 범위보다 넓음) |
| `src/**` | RED 단계 — 미수정 |

---

## 6. pytest 결과

| 항목 | 값 |
|------|-----|
| 명령 | `python -m pytest tests/ -v` |
| collected | **9** |
| 결과 | **9 failed** (기대된 RED) |

| RED ID | FAIL 한 줄 |
|--------|------------|
| U-IN-01 ~ U-OUT-01 | `Failed: RED: U-IN-* / U-OUT-01 — 구현 없음, 의도적 실패` |
| D-CNV-01 ~ D-CNV-03 | `Failed: RED: D-CNV-* — 구현 없음, 의도적 실패` |
| D-REG-01 | `Failed: RED: D-REG-01 — 구현 없음, 의도적 실패` |
| D-CFG-01 | `Failed: RED: D-CFG-01 — 구현 없음, 의도적 실패` |

---

## 7. 범위外 (PRD 요구만 — tests 없음)

| RED ID | Req | 비고 |
|--------|-----|------|
| U-IN-04 | FR-01 | 파싱 |
| U-IN-05 | FR-03 | 미등록 단위 |
| D-NFR-01 | NFR-01 | OCP |
| D-NFR-02 | NFR-02 | SRP |
| U-FMT-01 | EXT-03 | 포맷 |

---

## 8. 핵심 결정

| # | 결정 |
|---|------|
| 1 | **슬라이드 Dual-Track RED表 = tests/ 유일 범위** (9건) |
| 2 | Report 05의 11건은 **과잉** — 4건 삭제·2건 추가로 9건 확정 |
| 3 | D-REG-01·D-CFG-01은 슬라이드에 포함 → `blocked` 해제, RED 스켈레톤 작성 |
| 4 | `TEST_PLAN.md`가 Agent RED/GREEN **운영 정본** — PRD보다 RED 범위는 좁음 |
| 5 | Report/prompting 01~05는 **역사** — 개정하지 않음 |

---

## 9. 산출물 · 연동

| 산출물 | 경로 |
|--------|------|
| Report 06 | `Report/06-slide-red-scope-alignment.md` (본 문서) |
| Transcript 06 | `prompting/06-unit-converter-slide-red-scope-alignment.md` |
| RED 테스트 9건 | `tests/**/test_*.py` |
| conftest | `tests/conftest.py` |
| 운영 문서 | `docs/TEST_PLAN.md`, Skill, `.cursorrules` |

---

## 10. 세션 마무리 점검

| 항목 | 결과 |
|------|------|
| 슬라이드 9건 RED 스켈레톤 | **완료** |
| tests ↔ TEST_PLAN ↔ Skill 정합 | **완료** |
| pytest | **9 failed** |
| `src/**` | **미수정** |
| 다음 단계 | GREEN: D-CNV-01 (`to_meter`) |

---

## 11. TDD RED 권장 순서 (슬라이드 9건)

1. D-CNV-01 → D-CNV-02 → D-CNV-03  
2. D-REG-01 → D-CFG-01  
3. U-IN-01 → U-IN-02 → U-IN-03  
4. U-OUT-01  

```text
Phase=GREEN, Layer=entity, Track=Logic, Req=FR-02, TC=TC-FR-02, RED ID=D-CNV-01
```
