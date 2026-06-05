# Product Requirements Document (PRD)

## Length Unit Converter CLI

| 항목 | 내용 |
|------|------|
| **문서 버전** | 1.3 |
| **기준 문서** | `README.md`, UnitConverter_STEP1 Mom Test, PRD Summary 슬라이드, PRD→테스트 추적표, 목표 아키텍처 슬라이드 |
| **제품 범위** | 길이 단위 변환 CLI (`unit_converter`) |
| **작성 목적** | PRD·테스트·아키텍처에서 추적 가능한 요구사항 정의 (구현 방법 제외) |
| **추적 원칙** | 모든 FR / NFR / EXT 에 테스트 ID **1:1** 매핑 — 개념(PRD) → 코드(Test) 추적 |

---

## 1. 배경 및 문제

### 1.1 관찰된 문제 (Mom Test)

학습·과제 맥락에서 사용자는 하나의 길이 값을 **여러 단위**로 제출해야 할 때 다음 비용을 지불한다.

- 단위마다 **인터넷에서 공식·변환을 반복 검색**
- **계산기 수동 계산**과 **웹 변환 결과**를 **이중으로 비교**해 신뢰 확보
- 계산 자체는 빠르나, 브라우저·검색·입력·단위별 재작업·검증에 **약 10분** 소요 (지난주 과제 1건 기준)
- 변환 결과는 대체로 일치했으나, **검증 루틴의 번거로움**이 핵심 불편

### 1.2 제품이 해결할 것

| 해결 | 해결하지 않음 (Non-goal) |
|------|--------------------------|
| **한 번의 입력**으로 지원·등록 단위 전체 결과 제공 | 웹 브라우저·검색 엔진 대체 |
| **고정·일관된 변환 비율**으로 재현 가능한 결과 | 모든 실생활·산업 단위 커버 |
| **선택적 출력 포맷**으로 제출·확인 부담 감소 | GUI, 모바일 앱, 클라우드 서비스 |
| 잘못된 입력에 대한 **명확한 거부** | 단위 변환 교육 콘텐츠 제공 |

### 1.3 Problem Statement

**When** 학교/과제처럼 하나의 길이 값을 **여러 단위(feet → meter, yard 등)로 제출**해야 할 때,

**I** 인터넷에서 공식을 찾아 계산하고 단위마다 다시 검색하며, 계산기와 웹 변환 결과를 비교해 확인한다.

**Because** 단위마다 검색·입력·확인 경로가 따로라서, 계산은 빠른데도 **전체 작업에 약 10분**이 걸리고 **반복 검증이 번거롭다**.

**Unlike** 단일 단위 변환만 필요한 경우,

**multiple units from one source value** 를 **한 흐름**으로 내고 **한 번만 신뢰할 수 있는지 확인**할 수 없다.

---

## 2. 목표

1. `단위:값` 형식 입력 한 번으로 **meter, feet, yard** (및 등록 단위) 변환 결과를 **한 세트**로 제공한다.
2. 변환 비율은 **meter 기준**으로 정의·유지하며, feet↔yard 등은 meter를 경유해 일관되게 계산한다.
3. 기본 단위 외 **동적 단위 등록** 및 **설정 파일 로드**를 지원한다 (P1).
4. 사용자가 **JSON / CSV / 표(table)** 중 출력 형식을 선택할 수 있다 (P1).
5. 모든 FR / NFR / EXT 는 **자동화된 테스트로 검증 가능**해야 한다.
6. 목표 아키텍처(§13)를 만족하여 **OCP·SRP** 및 **Track A/B 테스트** 추적이 가능해야 한다.

---

## 3. 사용자 및 사용 맥락

| 페르소나 | 맥락 | 기대 행동 |
|----------|------|-----------|
| 학습자 / 과제 수행자 | feet 등 한 단위 입력 → meter·yard 등 **복수 단위** 제출·확인 | CLI 1회 실행으로 전 단위 결과 확인 |
| 실습 참여자 | README·PRD 기준 기능·품질 요구 충족 | 명세·테스트와 동작 일치 |

**주 사용 시나리오**

```bash
python -m unit_converter "meter:2.5"
```

동일 소스 값에 대해 지원·등록된 **모든 길이 단위**로 변환된 결과를 출력한다.

---

## 4. 기능 요구사항

### 4.1 Functional Requirements (P0)

| 요구 ID | 요구사항 |
|---------|----------|
| **FR-01** | `단위:값` 입력 파싱. 예: `meter:2.5` → `unit=meter`, `value=2.5` |
| **FR-02** | 입력 1건에 대해 **지원·등록된 모든 단위**로 변환 결과 제공 |
| **FR-03** | 미등록·미지원 단위 입력 시 **명확한 오류**. 예: 등록 전 `cubit:1` |
| **FR-04** | **음수** 값 거부. 예: `meter:-1` |
| **FR-05** | **잘못된 형식** 거부. 예: `:` 없음, 비숫자 값 |

### 4.2 비즈니스 규칙 (FR-02 하위)

| 규칙 ID | 내용 |
|---------|------|
| **BR-01** | `1 meter = 3.28084 feet`, `1 meter = 1.09361 yard` |
| **BR-02** | feet ↔ yard 등 직접 비율이 없는 조합은 **meter 경유**로 계산 |
| **BR-03** | 기본 단위: **meter**, **feet**, **yard** |

**변환 비율**

| 관계 | 연산 |
|------|------|
| meter → feet | × 3.28084 |
| meter → yard | × 1.09361 |
| feet → meter | ÷ 3.28084 |
| yard → meter | ÷ 1.09361 |
| feet ↔ yard | meter 환산 후 대상 단위로 변환 |

### 4.3 Extensions (P1)

| 요구 ID | 요구사항 |
|---------|----------|
| **EXT-01** | 변환 비율을 **JSON** 또는 **YAML** 설정 파일에서 로드. 예: `units.json` |
| **EXT-02** | 런타임 단위 등록. 예: `1 cubit = 0.4572 meter` — 등록 직후 변환에 반영 |
| **EXT-03** | `--format json \| csv \| table` 로 출력 형식 선택 |

### 4.4 Non-Functional Requirements (P0)

| 요구 ID | 요구사항 |
|---------|----------|
| **NFR-01** | **OCP**: 신규 단위(예: inch) 추가 시 변환 **핵심 로직을 광범위하게 수정하지 않고** 확장 |
| **NFR-02** | **SRP**: **변환 ≠ 파싱 ≠ 출력 ≠ 설정 로드** — Parser / Registry / Converter / Formatter 분리 |
| **NFR-03** | PRD 요구 ID ↔ 테스트 ID **1:1** 매핑 유지, 모든 `TC-*` 테스트 존재 |

### 4.5 출력 (FR-02 · EXT-03)

| 요구 | 상세 |
|------|------|
| 기본 표현 | 사람이 읽기 쉬운 **table** 형식. 예: `2.5 meter = 8.2021 feet` |
| 소스 값 유지 | 각 줄 왼쪽은 사용자 입력 **원래 값·단위** |
| 기대 예시 (`meter:2.5`) | `feet ≈ 8.2021`, `yard ≈ 2.7340` (BR-01 기준) |

```text
2.5 meter = 2.5 meter
2.5 meter = 8.2021 feet
2.5 meter = 2.7340 yard
...
```

---

## 5. 우선순위

| 우선순위 | 범위 | 포함 |
|----------|------|------|
| **P0** | 핵심 CLI·3단위·검증·표 출력·NFR·아키텍처 골격 | FR-01~05, NFR-01~03, §13 P0 항목 |
| **P1** | 설정·동적 등록·출력 포맷 | EXT-01~03 |

---

## 6. 수용 기준 (Acceptance Criteria)

### 6.1 P0

- [ ] `meter:2.5` 입력 시 feet·yard(및 meter) 결과가 BR-01·BR-02와 일치
- [ ] `feet:…`, `yard:…` 입력 시에도 meter 경유 결과 일치
- [ ] 형식 오류·비숫자·음수·미지원 단위 시 변환 없이 오류
- [ ] 한 입력에 **모든 등록 단위** 결과가 **한 실행**으로 출력
- [ ] Mom Test: 단위마다 재검색·이중 도구 비교 없이 단일 CLI 출력으로 확인 가능
- [ ] §13 아키텍처·§14 DoD 충족

### 6.2 P1

- [ ] `units.json`(또는 YAML) 로드 후 변환 결과 일치
- [ ] cubit 등 신규 단위 등록 후 변환에 포함
- [ ] `--format json|csv|table` 각각 유효 출력

---

## 7. 미결정 사항 (Open Questions)

| # | 질문 | 영향 |
|---|------|------|
| OQ-1 | 출력 소수 **반올림 자릿수** (README `8.2` vs 슬라이드 `8.2021`) | TC-FR-02 기대값 |
| OQ-2 | 입력과 **동일 단위** 줄 출력 포함 여부 | FR-02 출력 범위 |
| OQ-3 | 동적 등록 **CLI 문법** | EXT-02 |
| OQ-4 | 설정 파일 vs 런타임 등록 **우선순위** | EXT-01, EXT-02 |
| OQ-5 | 대화형 `input()` 입력 **필수 여부** (README 시드 호환) | CLI 범위 |

### 7.1 확정 가정 및 RED 게이트 (구현·테스트용)

> OQ 변경 시 본 절과 `docs/TEST_PLAN.md` 상태 열을 동시 갱신한다.

**확정 가정 (RED 허용)**

| OQ | SPEC 가정 | 영향 TC |
|----|-----------|---------|
| OQ-1 | **소수 4자리** (예: feet `8.2021`). `pytest.approx(..., rel=1e-4)` | TC-FR-02 |
| OQ-2 | **동일 단위 줄 포함** (`2.5 meter = 2.5 meter`) | TC-FR-02, TC-EXT-03 |
| OQ-5 | **P0는 argv만** (`python -m unit_converter "meter:2.5"`). `input()` 대화형은 P0 Non-goal | TC-FR-01 |

**RED 차단 (본 절·TEST_PLAN 확정 전)**

| OQ | 차단 TC | 해소 조건 |
|----|---------|-----------|
| OQ-3 | TC-EXT-02 | 등록 API/CLI 문법 명시 |
| OQ-4 | TC-EXT-01, TC-EXT-02 | 설정 vs 런타임 등록 우선순위 명시 |

**우선순위:** P0(FR-01~05, NFR-01~03) green 전 EXT RED 금지.

---

## 12. PRD → 테스트 추적표

### 12.1 원칙

- **모든 FR / NFR / EXT** 에 테스트 ID를 **정확히 1개** 부여한다.
- **테스트 ID 규칙:** `TC-{요구ID}` (예: FR-01 → `TC-FR-01`)
- 테스트 코드·주석에 `TC-*` ID를 명시해 **PRD → Test → 구현** 역추적이 가능해야 한다.

### 12.2 Functional Requirements (P0)

| 요구 ID | 테스트 ID | 요구 | Given | Then | P |
|---------|-----------|------|-------|------|---|
| FR-01 | **TC-FR-01** | `meter:2.5` 파싱 | 입력 `"meter:2.5"` | `unit == "meter"`, `value == 2.5` | P0 |
| FR-02 | **TC-FR-02** | 전 단위 출력 | `meter`, `2.5`, 기본 3단위 등록 | `feet ≈ 8.2021`, `yard ≈ 2.7340`; **모든 등록 단위** 결과 존재 | P0 |
| FR-03 | **TC-FR-03** | 미지 단위 | `"cubit:1"` (사전 등록 없음) | 명확한 오류; 변환 없음 | P0 |
| FR-04 | **TC-FR-04** | 음수 | `"meter:-1"` | 거부; 변환 없음 | P0 |
| FR-05 | **TC-FR-05** | 잘못된 형식 | `"meter"` 또는 `"meter:abc"` | 형식 오류; 변환 없음 | P0 |

**FR-02 보조 시나리오** (TC-FR-02 하나의 파라미터화·테이블 테스트로 포함 — 요구 ID 추가 없음)

| 시나리오 | Given | Then |
|----------|-------|------|
| feet 입력 | `feet` + 대표값 | meter·yard가 BR-01·BR-02와 일치 |
| yard 입력 | `yard` + 대표값 | meter·feet가 BR-01·BR-02와 일치 |
| feet↔yard 간접 | feet 값 1건 | yard = meter 경유와 일치 |

### 12.3 Non-Functional Requirements (P0)

| 요구 ID | 테스트 ID | 요구 | Given | Then | P |
|---------|-----------|------|-------|------|---|
| NFR-01 | **TC-NFR-01** | OCP — 신규 단위 | 기존 converter 회귀 테스트 | `inch` 등 **등록만**으로 변환 가능; **TC-FR-02 전부 통과**; converter 분기 목록 무변경 | P0 |
| NFR-02 | **TC-NFR-02** | SRP — 책임 분리 | 코드베이스 | Parser / Registry / Converter / Formatter / ConfigLoader **분리**; Converter가 stdin·print에 직접 의존하지 않음 | P0 |
| NFR-03 | **TC-NFR-03** | PRD↔Test 추적 | §12.5 표 | 모든 `TC-*`에 대응 테스트 존재; 누락 시 CI 실패 | P0 |

### 12.4 Extensions (P1)

| 요구 ID | 테스트 ID | 요구 | Given | Then | P |
|---------|-----------|------|-------|------|---|
| EXT-01 | **TC-EXT-01** | 설정 파일 | `units.json` (BR-01 동일 비율) | 로드 후 TC-FR-02와 동일 결과 | P1 |
| EXT-02 | **TC-EXT-02** | 동적 등록 | `1 cubit = 0.4572 meter` 등록 | `cubit:1` → meter `0.4572` (허용 오차); TC-FR-02에 cubit 포함 | P1 |
| EXT-03 | **TC-EXT-03** | 출력 포맷 | `meter:2.5`, `--format` 각각 | 유효한 JSON / CSV / table; **동일 변환 값** | P1 |

### 12.5 1:1 매핑 요약

| 요구 ID | 테스트 ID | P | PRD § |
|---------|-----------|---|-------|
| FR-01 | TC-FR-01 | P0 | §4.1 |
| FR-02 | TC-FR-02 | P0 | §4.1, §4.2 |
| FR-03 | TC-FR-03 | P0 | §4.1 |
| FR-04 | TC-FR-04 | P0 | §4.1 |
| FR-05 | TC-FR-05 | P0 | §4.1 |
| NFR-01 | TC-NFR-01 | P0 | §4.4 |
| NFR-02 | TC-NFR-02 | P0 | §4.4 |
| NFR-03 | TC-NFR-03 | P0 | §4.4 |
| EXT-01 | TC-EXT-01 | P1 | §4.3 |
| EXT-02 | TC-EXT-02 | P1 | §4.3 |
| EXT-03 | TC-EXT-03 | P1 | §4.3 |

**총 11 요구 × 11 테스트 (1:1)**

### 12.6 Mom Test · README ↔ 추적표

| Pain / README | 검증 테스트 |
|---------------|-------------|
| 단위마다 재검색 → 한 번에 전 단위 | TC-FR-02 |
| 이중 검증 번거로움 → 단일 재현 가능 출력 | TC-FR-02, TC-EXT-03 |
| 음수·형식·미지 단위 | TC-FR-04, TC-FR-05, TC-FR-03 |
| README OCP / SRP | TC-NFR-01, TC-NFR-02 |
| README 설정·등록·포맷 | TC-EXT-01 ~ TC-EXT-03 |
| 변환 정확성 테스트 | TC-FR-02 + BR-01 |

### 12.7 테스트 주석 예시 (추적용)

```python
# TC-FR-02 | PRD FR-02 | Given meter:2.5 Then feet≈8.2021 yard≈2.7340
def test_convert_meter_to_all_units(): ...
```

---

## 13. 목표 아키텍처 (Structural Requirements)

### 13.1 아키텍처 목적

| 목적 | 설명 |
|------|------|
| **OCP** | 신규 단위 추가 시 **Converter** 광범위 수정 없이 확장 |
| **SRP** | 변환 ≠ 파싱 ≠ 출력 ≠ 설정 로드 분리 |
| **테스트 추적** | **Track B (Domain)** + **Track A (Boundary)** |

> 슬라이드의 Java/C++ 예시는 참고용 부록. **필수 구조는 Python 패키지 `unit_converter`.**

### 13.2 필수 패키지 구조

```text
unit_converter/
├── domain/
│   ├── length_unit      # 단위 계약: name, to_meter (또는 meter 대비 계수)
│   ├── unit_registry    # 단위 등록·조회 (OCP 핵심)
│   └── converter        # meter 기준 → 전 단위 변환
├── infrastructure/
│   └── config_loader    # JSON/YAML 비율 로드 (EXT-01)
├── app/
│   ├── input_parser     # "unit:value" 파싱·검증
│   └── output_formatter # json | csv | table
├── cli                  # CLI 진입점
└── tests/
    ├── test_converter   # Track B — Domain
    └── test_cli         # Track A — Boundary
```

| 구조 ID | 경로(논리) | 필수 |
|---------|------------|------|
| ARCH-01 | `unit_converter/domain/` | Must |
| ARCH-02 | `unit_converter/infrastructure/` | Must (P1: EXT-01) |
| ARCH-03 | `unit_converter/app/` | Must |
| ARCH-04 | `unit_converter/cli` | Must |
| ARCH-05 | `unit_converter/tests/` | Must |

### 13.3 컴포넌트 책임 (SRP)

| 컴포넌트 | 책임 (Must) | Must Not |
|----------|-------------|----------|
| **length_unit** | 단위 식별, meter 환산 계약 | 파싱, stdout, 파일 I/O |
| **unit_registry** | 등록·조회; 기본 3단위; 동적 등록 (EXT-02) | 변환식 전개, 출력 포맷 |
| **converter** | 입력값 → 모든 등록 단위 결과 (FR-02, BR) | `input()`, `print`, 설정 파일 읽기 |
| **config_loader** | units.json / YAML → registry (EXT-01) | 사용자 입력 파싱 |
| **input_parser** | `단위:값` 파싱; FR-01, FR-03~05 | 변환 계산 |
| **output_formatter** | table / json / csv (EXT-03) | 비율 정의·등록 |
| **cli** | parser → converter → formatter 조립 | 도메인 변환 로직 직접 구현 |

### 13.4 OCP — 확장 규칙 (NFR-01)

| 확장 | 허용 변경 | 금지 변경 |
|------|-----------|-----------|
| inch 등 단위 추가 | `length_unit` + `registry.register()` 또는 설정 1줄 | converter 내 `if unit == "feet"` 분기 확장 |
| cubit 동적 등록 | `registry.register("cubit", 0.4572)` | FR-02 변환 루프 재작성 |
| json 출력 | `output_formatter` 추가 | `converter` 수정 |

### 13.5 데이터·제어 흐름

```mermaid
flowchart LR
    CLI[cli] --> P[input_parser]
    P --> C[converter]
    R[unit_registry] --> C
    L[config_loader] --> R
    C --> F[output_formatter]
    F --> OUT[stdout]
```

### 13.6 테스트 아키텍처 (Track A / Track B)

| 트랙 | 테스트 모듈 | 검증 대상 | 매핑 TC (주) |
|------|---------------|-----------|----------------|
| **Track B — Domain** | `tests/test_converter.py` | registry, converter, BR, OCP | TC-FR-02, TC-FR-03, TC-NFR-01, TC-EXT-01, TC-EXT-02 |
| **Track A — Boundary** | `tests/test_cli.py` | 파싱, CLI, 포맷, 오류 | TC-FR-01, TC-FR-04, TC-FR-05, TC-EXT-03 |

**권장 분리**

| 테스트 (논리) | TC |
|---------------|-----|
| parser / cli | TC-FR-01, TC-FR-04, TC-FR-05 |
| registry / config | TC-EXT-01, TC-EXT-02, TC-FR-03 |
| formatter | TC-EXT-03 |

각 `TC-*`는 최소 하나의 테스트 함수에 ID 명시. Track A·B 중 하나에 소속 (ID 중복 금지).

### 13.7 아키텍처 ↔ PRD ↔ 테스트

| 컴포넌트 | PRD | 테스트 ID |
|----------|-----|-----------|
| `input_parser` | FR-01, FR-04, FR-05 | TC-FR-01, TC-FR-04, TC-FR-05 |
| `converter` + `unit_registry` | FR-02, FR-03, BR | TC-FR-02, TC-FR-03 |
| `unit_registry` + `length_unit` | NFR-01, EXT-02 | TC-NFR-01, TC-EXT-02 |
| 7모듈 SRP | NFR-02 | TC-NFR-02 |
| 전체 TC 존재 | NFR-03 | TC-NFR-03 |
| `config_loader` | EXT-01 | TC-EXT-01 |
| `output_formatter` | EXT-03 | TC-EXT-03 |
| `cli` | CLI 실행 | TC-EXT-03 (Track A) |

### 13.8 시드 코드(`UnitConverter.py`)와의 관계

| 시드 | 목표 |
|------|------|
| 단일 `main()` | cli는 조립만 |
| `if unit == "meter"` | registry + converter |
| `input()` / `print()` in main | parser / formatter / cli |
| 테스트 없음 | `tests/` Track A·B 필수 |

### 13.9 아키텍처 수용 기준

- [ ] ARCH-01~05 패키지 구조 존재
- [ ] TC-NFR-02: 5역할 모듈 분리
- [ ] TC-NFR-01: converter 수정 없이 단위 추가 후 TC-FR-02 통과
- [ ] TC-FR-02: Track B, I/O 없이 실행
- [ ] TC-FR-01, TC-FR-04, TC-FR-05, TC-EXT-03: Track A
- [ ] `python -m unit_converter "meter:2.5"` CLI 진입

---

## 14. Definition of Done (통합)

| 영역 | 완료 조건 |
|------|-----------|
| PRD P0 | TC-FR-01 ~ TC-FR-05, TC-NFR-01 ~ TC-NFR-03 통과 |
| PRD P1 | TC-EXT-01 ~ TC-EXT-03 통과 |
| 아키텍처 | §13.2~13.4, §13.9 ARCH-AC |
| 추적 | 모든 테스트에 `TC-*` 주석; §12.5·§13.7 누락 없음 |

**TDD 권장 순서:** Track B (Converter) → Track A (CLI / Parser / Formatter)

---

## 15. 문서 이력

| 버전 | 날짜 | 변경 |
|------|------|------|
| 1.0 | 2026-06-05 | 초안 (README, Mom Test, PRD Summary) |
| 1.1 | 2026-06-05 | §12 PRD→테스트 추적표 |
| 1.2 | 2026-06-05 | §13 목표 아키텍처, Track A/B, §14 DoD, `docs/PRD.md` 생성 |
| 1.3 | 2026-06-05 | §7.1 OQ 가정·RED 게이트; docs 통합(`TEST_PLAN.md`) |

---

## 부록: 요구 출처 매트릭스

| 출처 | PRD 반영 |
|------|----------|
| README 기본 | FR-01~05, BR, §4.5 |
| README 품질 | NFR-01, NFR-02 |
| README 추가 | EXT-01~03 |
| PRD Summary 슬라이드 | CLI 모듈, `--format`, `units.json`, 출력 예시 |
| PRD→테스트 추적표 슬라이드 | §12 전체 |
| 목표 아키텍처 슬라이드 | §13 전체 |
| Mom Test | §1, TC-FR-02, §12.6 |
