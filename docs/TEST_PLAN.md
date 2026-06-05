# TEST PLAN — Dual-Track RED · 추적 · 상태

> Given/Then 상세: `docs/PRD.md` §12. OQ 가정: PRD §7.1.  
> **정본 Test ID:** `TC-{ReqID}` (PRD DoD). **RED ID:** `U-IN-*` / `U-OUT-*` / `D-CNV-*` / `D-REG-*` / `D-CFG-*` (Dual-Track RED 설계표).

## 문서 체인

```text
docs/PRD.md → docs/TEST_PLAN.md → tests/** → src/**
```

## ID 체계

| 역할 | 형식 | 예 | 권위 |
|------|------|-----|------|
| Requirement | `FR-*`, `NFR-*`, `EXT-*` | FR-02 | PRD |
| **Canonical Test** | `TC-{ReqID}` | TC-FR-02 | **정본** — 주석·DoD·CI |
| **RED ID (UI)** | `U-IN-*`, `U-OUT-*`, `U-FMT-*` | U-IN-03 | Track A, boundary |
| **RED ID (Logic)** | `D-CNV-*`, `D-REG-*`, `D-CFG-*`, `D-NFR-*` | D-CNV-02 | Track B, entity/control |

- RED ID **여러 개 → Canonical TC 하나** 가능 (예: D-CNV-01~03 → TC-FR-02).
- 주석·선언: `TC-*` 필수 + `RED ID=` 병기. RED ID 단독 사용 금지.

---

## Track A — UI / Boundary

| RED ID | Given | Then (Expected RED) | Canonical TC | Req | Layer | 테스트 파일 | 상태 |
|--------|-------|---------------------|--------------|-----|-------|-------------|------|
| **U-IN-01** | `""` | 형식 오류 메시지, 변환 없음 | TC-FR-05 | FR-05 | boundary | `tests/boundary/test_u_in_01.py` | ready |
| **U-IN-02** | `meter` (콜론 없음) | 형식 오류, 변환 없음 | TC-FR-05 | FR-05 | boundary | `tests/boundary/test_u_in_02.py` | ready |
| **U-IN-03** | `meter:-1` | 음수 거부, 변환 없음 | TC-FR-04 | FR-04 | boundary | `tests/boundary/test_u_in_03.py` | ready |
| **U-IN-04** | `meter:2.5` | `unit=meter`, `value=2.5` (argv 파싱) | TC-FR-01 | FR-01 | boundary | `tests/boundary/test_u_in_04.py` | ready |
| **U-IN-05** | `cubit:1` (미등록) | 명확한 오류, 변환 없음 | TC-FR-03 | FR-03 | boundary | `tests/boundary/test_u_in_05.py` | ready |
| **U-OUT-01** | `meter:2.5` | **3줄 이상** table 출력 (스켈레톤) | TC-FR-02 | FR-02 | boundary | `tests/boundary/test_u_out_01.py` | ready |
| **U-FMT-01** | `meter:2.5`, `--format` 각각 | 유효 JSON/CSV/table, 동일 변환 값 | TC-EXT-03 | EXT-03 | boundary | `tests/boundary/test_u_fmt_01.py` | blocked |

---

## Track B — Domain / Logic

| RED ID | 함수(논리) | Given / Then (Expected RED) | Canonical TC | Req | Layer | 테스트 파일 | 상태 |
|--------|------------|----------------------------|--------------|-----|-------|-------------|------|
| **D-CNV-01** | `to_meter` | `1 feet` → `≈0.3048` m (±ε) | TC-FR-02 | FR-02 | entity | `tests/entity/test_d_cnv_01.py` | ready |
| **D-CNV-02** | `convert_all` | `2.5 m` → feet `≈8.20210` (**5자리**, RED 설계표) | TC-FR-02 | FR-02 | entity | `tests/entity/test_d_cnv_02.py` | ready |
| **D-CNV-03** | `convert_all` | feet→yard, **meter 경유 일치** | TC-FR-02 | FR-02 | entity | `tests/entity/test_d_cnv_03.py` | ready |
| **D-NFR-01** | (OCP) | inch **등록만**으로 변환; converter 분기 무변경 | TC-NFR-01 | NFR-01 | entity | `tests/entity/test_d_nfr_01.py` | ready |
| **D-NFR-02** | (SRP) | Parser/Registry/Converter/Formatter/ConfigLoader 분리 | TC-NFR-02 | NFR-02 | control | `tests/control/test_d_nfr_02.py` | ready |
| **D-REG-01** | `register` | cubit `0.4572` m 등록 → 변환 가능 | TC-EXT-02 | EXT-02 | entity | `tests/entity/test_d_reg_01.py` | blocked |
| **D-CFG-01** | `load` (json) | 깨진 파일 → `ConfigError`, 변환 없음 | TC-EXT-01 | EXT-01 | control | `tests/control/test_d_cfg_01.py` | blocked |

> **OQ-1:** D-CNV-02는 RED 설계표 **5자리** (`8.20210`). U-OUT-01·전체 TC-FR-02 통합 시 PRD §7.1 **4자리** (`8.2021`)와 정렬 — GREEN 전 TEST_PLAN·PRD §7.1 중 하나로 통일.

---

## Canonical TC ↔ RED ID (역매핑)

| Canonical TC | Req | RED ID |
|--------------|-----|--------|
| TC-FR-01 | FR-01 | U-IN-04 |
| TC-FR-02 | FR-02 | D-CNV-01, D-CNV-02, D-CNV-03, U-OUT-01 |
| TC-FR-03 | FR-03 | U-IN-05 |
| TC-FR-04 | FR-04 | U-IN-03 |
| TC-FR-05 | FR-05 | U-IN-01, U-IN-02 |
| TC-NFR-01 | NFR-01 | D-NFR-01 |
| TC-NFR-02 | NFR-02 | D-NFR-02 |
| TC-NFR-03 | NFR-03 | (본 표·PRD §12.5 완전성 점검) |
| TC-EXT-01 | EXT-01 | D-CFG-01 |
| TC-EXT-02 | EXT-02 | D-REG-01 |
| TC-EXT-03 | EXT-03 | U-FMT-01 |

## BR ↔ RED ID

| BR | 검증 RED ID |
|----|-------------|
| BR-01 | D-CNV-02, U-OUT-01 |
| BR-02 | D-CNV-03 |
| BR-03 | D-CNV-01~03, U-OUT-01 |

## 상태 범례

| 상태 | 의미 |
|------|------|
| `ready` | RED 가능 |
| `blocked` | OQ·P0 미충족 — RED 금지 |
| `red` | 실패 테스트 존재 |
| `green` | 통과 |
| `refactor` | REFACTOR 완료 |

## TDD RED 권장 순서

**Track B (Logic) — Domain 먼저**

1. D-CNV-01 → D-CNV-02 → D-CNV-03  
2. D-NFR-01 → D-NFR-02  

**Track A (UI) — Boundary**

3. U-IN-04 (파싱) → U-IN-01 → U-IN-02 → U-IN-03 → U-IN-05  
4. U-OUT-01  

**P1 (blocked 해소 후)**

5. D-CFG-01 → D-REG-01 → U-FMT-01  

## 테스트 주석 형식

```python
# TC-FR-02 | FR-02 | RED ID=D-CNV-02 | Given 2.5 meter Then feet≈8.20210
# TC-FR-05 | FR-05 | RED ID=U-IN-02 | Given meter Then format error
```

TDD 선언 예:

```text
Phase=RED, Layer=entity, Track=Logic, Req=FR-02, TC=TC-FR-02, RED ID=D-CNV-02
```
