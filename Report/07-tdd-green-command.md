# Report 07 — `/tdd-green` Cursor Command 작성

| 항목 | 내용 |
|------|------|
| **프로젝트** | UnitConverter_15 |
| **세션** | 채팅 전체 — Part G (`/tdd-green` Command 설계·작성 + Export) |
| **날짜** | 2026-06-05 |

## Part G 요약

Report 06까지 완료된 **RED 스켈레톤 9건**·운영 문서를 전제로, TDD **GREEN 단계** 전용 Cursor Command `.cursor/commands/tdd-green.md`를 신규 작성했다. 기존 `tdd-red.md`·Skill §3·`.cursorrules` TDD 게이트와 **대칭** 구조로 정렬.

> **미수행:** GREEN 구현 · REFACTOR · `tdd-refactor.md` · `tests/**`/`src/**` 수정 · pytest 실행

---

## 1. 세션 작업 목록

| # | 프롬프트 | 결과 |
|---|----------|------|
| 1 | `/tdd-green` Command 먼저 작성 (`tdd-red.md` 참고) | Ask mode — 설계 분석·초안 제시 |
| 2 | 진행해줘 | Agent mode — `.cursor/commands/tdd-green.md` 생성 |
| 3 | `tdd-refactor`는 다음에 | 보류 확인 |
| 4 | Report · Export Transcript (본 요청) | `Report/07-…`, `prompting/07-…`, README 갱신 |

---

## 2. Report 01~06과의 관계

| Report | 범위 | 본 세션과의 연결 |
|--------|------|------------------|
| **01~02** | Harness · TEST_PLAN · Skill | TDD Phase 게이트·ID 체계 **정본** |
| **04~06** | RED 스켈레톤 · 슬라이드 9건 정렬 | GREEN **입력** — 9건 `pytest.fail` RED 상태 |
| **07** | 본 세션 | RED 다음 단계 **Command** 추가 |

**문서·Command 체인:**

```text
docs/PRD.md → docs/TEST_PLAN.md → tests/** (RED) → src/** (GREEN)
.cursor/commands/tdd-red.md → tdd-green.md → (예정) tdd-refactor.md
```

---

## 3. 배경 · 목적

| 항목 | 내용 |
|------|------|
| 문제 | RED Command(`tdd-red.md`)만 있고 GREEN 전용 Command 없음 |
| 목표 | **선택한 테스트 1건**을 통과시키는 **최소 구현** 절차를 Agent에 고정 |
| 참조 | `tdd-red.md`, `.cursor/skills/unit-converter-tdd/SKILL.md` §3, `.cursorrules` TDD 게이트 |

---

## 4. `tdd-red.md` ↔ `tdd-green.md` 대칭

| 항목 | RED | GREEN |
|------|-----|-------|
| Phase 선언 | `Phase: red \| Layer: … \| Track: …` | `Phase: green \| Layer: … \| Track: …` |
| 수정 대상 | `tests/**`만 | `src/**`만 |
| pytest 목표 | **실패** (구현 없음) | **통과** |
| 범위 | 실패 테스트 1건 | 최소 구현 1 RED ID |
| 보고 | FAIL 요약 | PASS 요약 |
| 금지 (상호) | `src/` 수정 | `tests/` 수정 |

---

## 5. Command 핵심 설계 결정

| # | 결정 | 근거 |
|---|------|------|
| 1 | **전제 조건** — `pytest.fail` 스켈레톤만 있으면 GREEN 중단, `/tdd-red` 선행 | 현재 9건 RED는 스켈레톤; Skill·rules는 GREEN中 `tests/**` 수정 금지 |
| 2 | RED 실패 **재확인** 후 구현 | 이미 통과한 TC에 불필요한 구현 방지 |
| 3 | 구현 전 **`src/` 파일 목록 선언** | Skill §3 “최소 구현 범위 선언” |
| 4 | 단건 pytest → **Layer 회귀** pytest | Skill §7 Test/Review Loop |
| 5 | REFACTOR 혼입 **금지** | Phase 게이트 분리 |
| 6 | ECB·Mock·OQ 규칙 **절차 7·금지**에 명시 | Skill §5·§6, PRD §7.1 |
| 7 | `tdd-refactor.md`는 **별도 세션** | 사용자 보류 |

---

## 6. 산출 파일

| 파일 | 내용 |
|------|------|
| `.cursor/commands/tdd-green.md` | GREEN Phase Command (89행) |

### Command 구조 (섹션)

| 섹션 | 역할 |
|------|------|
| 필수 선언 | Phase/Layer/Track + 상세 선언 예 |
| 목적 | 1 RED ID · 최소 구현 · tests 수정 금지 |
| 전제 조건 | AAA RED 완료 · TEST_PLAN `red` · `blocked` 중단 |
| 절차 | 11단계 (RED ID → PRD/TEST_PLAN → 실패 확인 → src 구현 → pytest → 회귀) |
| pytest 예시 | entity/boundary 경로 |
| 보고 형식 | Skill §8 항목 |
| 금지 | tests 수정 · 과잉 구현 · REFACTOR · ECB 위반 |

---

## 7. TDD Command 사용 흐름 (현재)

```text
/tdd-red       →  AAA + 실제 assert, ImportError/AssertionError 의도적 실패
/tdd-green     →  src/** 최소 구현, 대상 TC 통과 + Layer 회귀
/tdd-refactor  →  (미작성) 구조 개선, 전체 pytest
```

**첫 GREEN 대상** (`docs/TEST_PLAN.md` 권장 순서):

```text
Phase=GREEN, Layer=entity, Track=Logic, Req=FR-02, TC=TC-FR-02, RED ID=D-CNV-01
```

---

## 8. 현재 프로젝트 상태 (변경 없음)

| 항목 | 상태 |
|------|------|
| RED 테스트 | 9건 (`pytest.fail` 스켈레톤) |
| `src/**` | `__init__.py`만 — **비즈니스 미구현** |
| pytest | Report 06 기준 **9 failed** (본 세션 미실행) |
| Command | `tdd-red.md` + **`tdd-green.md`** (신규) |

---

## 9. 산출물 · 연동

| 산출물 | 경로 |
|--------|------|
| Report 07 | `Report/07-tdd-green-command.md` (본 문서) |
| Transcript 07 | `prompting/07-unit-converter-tdd-green-command.md` |
| GREEN Command | `.cursor/commands/tdd-green.md` |

---

## 10. 세션 마무리 점검

| 항목 | 결과 |
|------|------|
| `tdd-green.md` 작성 | **완료** |
| `tdd-red.md` 대칭·Skill 정합 | **완료** |
| `tests/**` · `src/**` | **미수정** |
| `tdd-refactor.md` | **보류** (사용자 다음 진행) |
| 다음 단계 | `/tdd-red` D-CNV-01 (AAA 본문) → `/tdd-green` D-CNV-01 |
