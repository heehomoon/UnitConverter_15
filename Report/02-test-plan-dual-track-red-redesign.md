# Report 02 — Dual-Track RED 설계표 · TEST_PLAN 재설계

| 항목 | 내용 |
|------|------|
| **프로젝트** | UnitConverter_01 |
| **세션** | 채팅 전체 — Part B (슬라이드 정렬 ~ Export) |
| **날짜** | 2026-06-05 |

## Part B 요약

슬라이드 **Dual-Track RED 설계표**와 프로젝트를 비교한 뒤, `TEST_PLAN.md`를 **U-IN-* / D-CNV-*** 체계로 재설계하고 관련 문서를 동기화했다.

## 1. 슬라이드 vs 프로젝트 (재설계 전)

| | 슬라이드 | 프로젝트 (구) |
|---|----------|----------------|
| UI RED ID | U-IN-*, U-OUT-* | U-01, U-04, U-05 |
| Logic RED ID | D-CNV-*, D-REG-*, D-CFG-* | D-02, D-03, D-EXT-* |
| 단위 | 시나리오·함수 | 요구(FR) 1:1 |
| RED 순서 | 표 순 (A→B 혼재) | Logic Track 우선 |

**결론:** 개념(Track A/B)은 동일, **ID·세분화·파일명** 불일치.

## 2. TEST_PLAN 재설계 (현재 정본)

### ID 체계

| 역할 | 형식 |
|------|------|
| Canonical | `TC-{ReqID}` (PRD DoD) |
| RED UI | `U-IN-*`, `U-OUT-*`, `U-FMT-*` |
| RED Logic | `D-CNV-*`, `D-REG-*`, `D-CFG-*`, `D-NFR-*` |
| 매핑 | **RED ID N개 → TC 1개** 허용 |

### Track A — UI / Boundary

| RED ID | Given | Then | TC |
|--------|-------|------|-----|
| U-IN-01 | `""` | 형식 오류 | TC-FR-05 |
| U-IN-02 | `meter` | 형식 오류 | TC-FR-05 |
| U-IN-03 | `meter:-1` | 음수 거부 | TC-FR-04 |
| U-IN-04 | `meter:2.5` | 파싱 | TC-FR-01 |
| U-IN-05 | `cubit:1` | 미등록 오류 | TC-FR-03 |
| U-OUT-01 | `meter:2.5` | 3줄+ 출력 | TC-FR-02 |
| U-FMT-01 | `--format` | json/csv/table | TC-EXT-03 (blocked) |

### Track B — Domain / Logic

| RED ID | 함수 | Then | TC |
|--------|------|------|-----|
| D-CNV-01 | to_meter | 1 feet → ≈0.3048 m | TC-FR-02 |
| D-CNV-02 | convert_all | 2.5 m → feet ≈8.20210 (5자리) | TC-FR-02 |
| D-CNV-03 | convert_all | feet→yard meter 경유 | TC-FR-02 |
| D-NFR-01 | OCP | inch 등록만 | TC-NFR-01 |
| D-NFR-02 | SRP | 모듈 분리 | TC-NFR-02 |
| D-REG-01 | register | cubit | TC-EXT-02 (blocked) |
| D-CFG-01 | load json | ConfigError | TC-EXT-01 (blocked) |

### TC-FR-02 역매핑

`D-CNV-01`, `D-CNV-02`, `D-CNV-03`, `U-OUT-01` → **TC-FR-02**

## 3. OQ-1 (자릿수)

| 출처 | feet 기대값 |
|------|-------------|
| D-CNV-02 (RED表) | 8.20210 (5자리) |
| PRD §7.1 | 8.2021 (4자리) |

→ GREEN 전 **한쪽으로 통일** 필요.

## 4. RED 권장 순서 (현재)

1. D-CNV-01 → D-CNV-02 → D-CNV-03  
2. D-NFR-01 → D-NFR-02  
3. U-IN-04 → U-IN-01~03, U-IN-05 → U-OUT-01  
4. P1: D-CFG-01, D-REG-01, U-FMT-01  

## 5. 연동 수정

- `docs/TEST_PLAN.md`
- `.cursorrules`
- `.cursor/commands/tdd-red.md`
- `.cursor/skills/unit-converter-tdd/SKILL.md`
- `.cursor/skills/unit-converter-tdd/reference.md`

## 6. Report · prompting (본 채팅)

- `Report/01`, `Report/02` (본 문서)
- `prompting/02` Export Transcript

## 7. 다음 작업

```text
Phase=RED, Layer=entity, Track=Logic, Req=FR-02, TC=TC-FR-02, RED ID=D-CNV-01
```

파일: `tests/entity/test_d_cnv_01.py` — `src/` 수정 금지.
