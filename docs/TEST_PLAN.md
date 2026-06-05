# TEST PLAN — Dual-Track RED · 추적 · 상태

> Given/Then 상세: `docs/PRD.md` §12. OQ 가정: PRD §7.1.  
> **정본 Test ID:** `TC-{ReqID}` (PRD DoD). **RED ID:** `U-IN-*` / `U-OUT-*` / `D-CNV-*` / `D-REG-*` / `D-CFG-*` (Dual-Track RED 설계표).

## 세션 RED 범위 (슬라이드 설계표)

본 프로젝트 **현재 RED/GREEN 대상**은 슬라이드 **Dual-Track RED 설계표 9건**만 해당한다.

```text
Track A: U-IN-01, U-IN-02, U-IN-03, U-OUT-01
Track B: D-CNV-01, D-CNV-02, D-CNV-03, D-REG-01, D-CFG-01
```

> PRD의 FR-01·FR-03·NFR-01·NFR-02 등은 요구사항으로 유지되나, **본 세션 RED ID 범위外**. U-FMT-01은 슬라이드·PRD P1 EXT-03용 — 테스트 미작성.

## 문서 체인

```text
docs/PRD.md → docs/TEST_PLAN.md → tests/** → src/**
```

## ID 체계

| 역할 | 형식 | 예 | 권위 |
|------|------|-----|------|
| Requirement | `FR-*`, `NFR-*`, `EXT-*` | FR-02 | PRD |
| **Canonical Test** | `TC-{ReqID}` | TC-FR-02 | **정본** — 주석·DoD·CI |
| **RED ID (UI)** | `U-IN-*`, `U-OUT-*` | U-IN-03 | Track A, boundary |
| **RED ID (Logic)** | `D-CNV-*`, `D-REG-*`, `D-CFG-*` | D-CNV-02 | Track B, entity/control |

- RED ID **여러 개 → Canonical TC 하나** 가능 (예: D-CNV-01~03 → TC-FR-02).
- 주석·선언: `TC-*` 필수 + `RED ID=` 병기. RED ID 단독 사용 금지.

---

## Track A — UI / Boundary

| RED ID | Given | Then (Expected RED) | Canonical TC | Req | Layer | 테스트 파일 | 상태 |
|--------|-------|---------------------|--------------|-----|-------|-------------|------|
| **U-IN-01** | `""` | 형식 오류 메시지, 변환 없음 | TC-FR-05 | FR-05 | boundary | `tests/boundary/test_u_in_01.py` | green |
| **U-IN-02** | `meter` (콜론 없음) | 형식 오류, 변환 없음 | TC-FR-05 | FR-05 | boundary | `tests/boundary/test_u_in_02.py` | green |
| **U-IN-03** | `meter:-1` | 음수 거부, 변환 없음 | TC-FR-04 | FR-04 | boundary | `tests/boundary/test_u_in_03.py` | green |
| **U-OUT-01** | `meter:2.5` | **3줄 이상** table 출력 (스켈레톤) | TC-FR-02 | FR-02 | boundary | `tests/boundary/test_u_out_01.py` | green |

---

## Track B — Domain / Logic

| RED ID | 함수(논리) | Given / Then (Expected RED) | Canonical TC | Req | Layer | 테스트 파일 | 상태 |
|--------|------------|----------------------------|--------------|-----|-------|-------------|------|
| **D-CNV-01** | `to_meter` | `1 feet` → `≈0.3048` m (±ε) | TC-FR-02 | FR-02 | entity | `tests/entity/test_d_cnv_01.py` | green |
| **D-CNV-02** | `convert_all` | `2.5 m` → feet `≈8.20210` (**5자리**, RED 설계표) | TC-FR-02 | FR-02 | entity | `tests/entity/test_d_cnv_02.py` | green |
| **D-CNV-03** | `convert_all` | feet→yard, **meter 경유 일치** | TC-FR-02 | FR-02 | entity | `tests/entity/test_d_cnv_03.py` | green |
| **D-REG-01** | `register` | cubit `0.4572` m 등록 → 변환 가능 | TC-EXT-02 | EXT-02 | entity | `tests/entity/test_d_reg_01.py` | green |
| **D-CFG-01** | `load` (json) | 깨진 파일 → `ConfigError`, 변환 없음 | TC-EXT-01 | EXT-01 | control | `tests/control/test_d_cfg_01.py` | green |

> **OQ-1:** D-CNV-02는 RED 설계표 **5자리** (`8.20210`). U-OUT-01·전체 TC-FR-02 통합 시 PRD §7.1 **4자리** (`8.2021`)와 정렬 — GREEN 전 TEST_PLAN·PRD §7.1 중 하나로 통일.

---

## 범위外 — PRD 요구만 (본 세션 RED 미포함)

| RED ID | Given / Then | Canonical TC | Req | 비고 |
|--------|--------------|--------------|-----|------|
| U-IN-04 | `meter:2.5` → 파싱 | TC-FR-01 | FR-01 | 슬라이드表 外 |
| U-IN-05 | `cubit:1` → 미등록 오류 | TC-FR-03 | FR-03 | 슬라이드表 外 |
| D-NFR-01 | inch 등록만 (OCP) | TC-NFR-01 | NFR-01 | 슬라이드表 外 |
| D-NFR-02 | ECB SRP 모듈 분리 | TC-NFR-02 | NFR-02 | 슬라이드表 外 |
| U-FMT-01 | `--format` json/csv/table | TC-EXT-03 | EXT-03 | 슬라이드·PRD P1 外 |

---

## Canonical TC ↔ RED ID (역매핑 · 슬라이드 범위)

| Canonical TC | Req | RED ID (슬라이드) |
|--------------|-----|-------------------|
| TC-FR-02 | FR-02 | D-CNV-01, D-CNV-02, D-CNV-03, U-OUT-01 |
| TC-FR-04 | FR-04 | U-IN-03 |
| TC-FR-05 | FR-05 | U-IN-01, U-IN-02 |
| TC-EXT-01 | EXT-01 | D-CFG-01 |
| TC-EXT-02 | EXT-02 | D-REG-01 |

## BR ↔ RED ID

| BR | 검증 RED ID |
|----|-------------|
| BR-01 | D-CNV-02, U-OUT-01 |
| BR-02 | D-CNV-03 |
| BR-03 | D-CNV-01~03, U-OUT-01 |

## 상태 범례

| 상태 | 의미 |
|------|------|
| `ready` | RED 가능 (스켈레톤 미작성) |
| `red` | 실패 테스트(스켈레톤) 존재 |
| `green` | 통과 |
| `refactor` | REFACTOR 완료 |
| `out_of_scope` | PRD 요구 있으나 슬라이드 RED表 外 |

## TDD RED 권장 순서 (슬라이드 9건)

**Track B (Logic) — Domain 먼저**

1. D-CNV-01 → D-CNV-02 → D-CNV-03  
2. D-REG-01 → D-CFG-01  

**Track A (UI) — Boundary**

3. U-IN-01 → U-IN-02 → U-IN-03  
4. U-OUT-01  

## 테스트 주석 형식

```python
# TC-FR-02 | FR-02 | RED ID=D-CNV-02 | Given 2.5 meter Then feet≈8.20210
# TC-FR-05 | FR-05 | RED ID=U-IN-02 | Given meter Then format error
```

TDD 선언 예:

```text
Phase=RED, Layer=entity, Track=Logic, Req=FR-02, TC=TC-FR-02, RED ID=D-CNV-02
```
