# Export Transcript — 07

| 항목 | 내용 |
|------|------|
| **번호** | 07 |
| **프로젝트** | UnitConverter_15 |
| **세션** | 현재 채팅창 전체 (`/tdd-green` Command 설계·작성 + Export) |
| **날짜** | 2026-06-05 |

---

## 세션 최종 산출물

| 산출물 | 경로 |
|--------|------|
| GREEN Command | `.cursor/commands/tdd-green.md` |
| Report | `Report/07-tdd-green-command.md` |
| Transcript | `prompting/07-…` (본 파일) |

> **주의:** GREEN **구현 미수행**. `tests/**` · `src/**` **미수정**. `tdd-refactor.md` **보류**.

---

## Prompt 1 — `/tdd-green` Command 작성 요청 (Ask mode)

```
/tdd-green	GREEN — 선택한 테스트 1건 최소 구현

라는 커맨드를 먼저 작성하고 싶어. @.cursor/commands/tdd-red.md 를 참고해줘
```

### Agent 수행 (Ask mode)

1. `tdd-red.md`, `unit-converter-tdd` Skill §3, `.cursorrules`, `docs/TEST_PLAN.md`, 기존 tests 구조 조사
2. RED ↔ GREEN **대칭표** 작성
3. **전제 조건** 도출 — 현재 9건 RED는 `pytest.fail` 스켈레톤만 존재; GREEN中 `tests/**` 수정 금지이므로 `/tdd-red`로 AAA 본문 선행 필요
4. `.cursor/commands/tdd-green.md` **전문 초안** 제시 (Ask mode — 파일 미생성)

### Agent 설계 요약 (Prompt 1 응답)

| 항목 | RED | GREEN |
|------|-----|-------|
| 수정 대상 | `tests/**` | `src/**` |
| pytest 목표 | 실패 | 통과 |
| 금지 | `src/` | `tests/` |

**제안 Command 섹션:** 필수 선언 · 목적 · 전제 조건 · 절차(11단계) · pytest 예시 · 보고 형식 · 금지

**사용 흐름:**

```text
/tdd-red    →  AAA + 실제 assert
/tdd-green  →  src 최소 구현
/tdd-refactor  →  (다음에 작성)
```

---

## Prompt 2 — 초안 파일 생성

```
진행해줘
```

### Agent 수행 (Agent mode)

`.cursor/commands/tdd-green.md` 생성 (89행).

### 생성 파일 전문

```markdown
# TDD GREEN — 선택한 테스트 1건 최소 구현

UnitConverter_01 Dual-Track TDD · GREEN 단계만 수행한다.

## 필수 선언

첫 줄에 반드시 아래 형식으로 선언한다.

Phase: green | Layer: entity/control/boundary | Track: Logic/UI

코드 작성 **전** 상세 선언 예:

Phase=GREEN, Layer=entity, Track=Logic, Req=FR-02, TC=TC-FR-02, RED ID=D-CNV-01

## 목적

* RED에서 실패 중인 **테스트 1건**을 통과시키기 위한 **최소 구현**만 작성한다.
* 한 번에 하나의 RED ID만 GREEN한다.
* GREEN 단계에서는 `tests/**`를 수정하지 않는다.

## 전제 조건

* 대상 RED ID의 테스트가 **실제 Arrange/Act/Assert**로 RED 완료 상태여야 한다.
* `pytest.fail("RED: …")` 스켈레톤만 있으면 GREEN **중단** → 먼저 `/tdd-red` 수행.
* `docs/TEST_PLAN.md`에서 대상 RED ID 상태가 `red`인지 확인. `blocked`면 GREEN 중단.

## 절차

1. 대상 RED ID 확인 — 사용자 지정 또는 TEST_PLAN 권장 순서 첫 1건
2. PRD §4·§12 Requirement ID·Given/Then 확인 (OQ §7.1)
3. TEST_PLAN Test ID·RED ID·테스트 파일 확인
4. Layer·Track 선언
5. RED 실패 재확인 (pytest)
6. 최소 구현 범위 선언 (`src/{entity,control,boundary}/`)
7. 최소 구현 (ECB·Mock 규칙)
8. 대상 TC pytest
9. 통과 확인
10. Layer 회귀 pytest
11. PRD·TEST_PLAN 범위 점검

## pytest 예시

python -m pytest tests/entity/test_d_cnv_01.py -q
python -m pytest tests/entity/test_d_cnv_01.py::test_d_cnv_01_feet_to_meter -v
python -m pytest tests/entity/ -q
python -m pytest tests/boundary/test_u_in_03.py -q
python -m pytest tests/boundary/ -q

## 보고 형식

Phase / Layer / Track / Requirement ID / Test ID / RED ID /
변경 파일 / 실행한 pytest / PASS 요약 / 다음 단계

## 금지

tests/** 수정 · assert 완화 · 과잉 구현 · 다중 RED ID GREEN ·
REFACTOR 혼입 · Domain Mock(Logic) · ECB 위반 · 슬라이드 9건 外 구현
```

---

## Prompt 3 — tdd-refactor 보류

```
아니 다음에 진행할거야
```

### Agent 응답

`tdd-refactor.md`는 사용자가 나중에 진행하기로 확인. 본 세션에서는 `tdd-green.md`만 완료.

---

## Prompt 4 — Report · Export Transcript

```
Report 폴더에 현재 작성하고 있는 프롬프트 채팅창 전체 내용을 통해서 작업한 내용을 정리해서 01, 02 순서를 나타내는 이름을 붙여서 작성해주고,
prompting 폴더에  현재 작성하고 있는 프롬프트 채팅창 전체 내용을 Export Transcript를 해줘
```

### Agent 수행

| 산출물 | 경로 |
|--------|------|
| Report 07 | `Report/07-tdd-green-command.md` |
| Transcript 07 | `prompting/07-unit-converter-tdd-green-command.md` (본 파일) |
| README | `prompting/README.md` 갱신 |

---

## 참조 파일 (본 세션 입력)

| 파일 | 역할 |
|------|------|
| `.cursor/commands/tdd-red.md` | 대칭 템플릿 |
| `.cursor/skills/unit-converter-tdd/SKILL.md` | §3 GREEN 절차 · §7 pytest 범위 · §8 보고 |
| `.cursorrules` | TDD Phase 게이트 (RED/GREEN/REFACTOR) |
| `docs/TEST_PLAN.md` | RED ID 9건 · 권장 GREEN 순서 · OQ-1 |
| `tests/entity/test_d_cnv_01.py` 등 | `pytest.fail` RED 스켈레톤 (GREEN 전 `/tdd-red` 필요) |

---

## Report · Transcript 체인

| # | Report | Transcript | 범위 |
|---|--------|------------|------|
| 01 | `Report/01-…` | `prompting/01-…` | Harness · PRD · AI Control |
| 02 | `Report/02-…` | `prompting/02-…` | TEST_PLAN 재설계 |
| 03 | `Report/03-…` | `prompting/03-…` | RED test plan D-CNV-01 · U-IN-04 |
| 04 | `Report/04-…` | `prompting/04-…` | RED skeleton D-CNV-01 |
| 05 | `Report/05-…` | `prompting/05-…` | RED skeleton 11건 |
| 06 | `Report/06-…` | `prompting/06-…` | 슬라이드 9건 정렬 + 문서 동기화 |
| 07 | `Report/07-…` | 본 파일 | `/tdd-green` Command 작성 |

---

## TDD Command · RED/GREEN 흐름 (현재)

```text
.cursor/commands/tdd-red.md     ✅
.cursor/commands/tdd-green.md   ✅ (본 세션)
.cursor/commands/tdd-refactor.md  ⏸ 보류
```

**다음 작업 권장:**

1. `/tdd-red` D-CNV-01 — `pytest.fail` → AAA + `to_meter` import/assert
2. `/tdd-green` D-CNV-01 — `src/entity/` `to_meter` 최소 구현
3. (별도 세션) `/tdd-refactor` Command 작성

```text
Phase=GREEN, Layer=entity, Track=Logic, Req=FR-02, TC=TC-FR-02, RED ID=D-CNV-01
```

---

## 이전 Transcript와 관계

Report 06에서 **슬라이드 RED 9건**·운영 문서 정렬 완료. 본 세션은 **구현 없이** TDD 워크플로 Command 한 단계(GREEN)를 추가. tests·src 상태는 Report 06과 동일.
