# Report 01 — 세션 3: Harness · Docs · AI Control

| 항목 | 내용 |
|------|------|
| **프로젝트** | UnitConverter_01 |
| **세션** | 채팅 전체 (8계층 설명 ~ TEST_PLAN 재설계 전반) — Part A |
| **날짜** | 2026-06-05 |

## Part A 요약

RED 이전 **실행 골격·명세·AI Control(rules/Skill/Command)** 을 준비했다. 구현·`test_*.py` 본문은 의도적으로 없음.

## 1. 8계층 + Hook (개념 정리)

| 계층 | 역할 (요약) |
|------|-------------|
| Model | PRD·TEST_PLAN 맥락으로 코드/테스트 생성 |
| Agent | RED→GREEN→REFACTOR 자율 실행 |
| Harness | `src/`, `tests/`, pytest |
| Rule | `.cursorrules` (헌법) |
| Skill | `unit-converter-tdd` 절차 |
| Command | `/tdd-red` |
| Tool/MCP | pytest, Shell |
| Test/Review Loop | Phase별 pytest |
| Hook | 미구현 (전략만 rules에 기록) |

**spec RED 전 체크리스트:** PRD, TEST_PLAN, ECB 골격, rules, (선택) Skill/Command.

## 2. Harness 산출물

| 파일 | 내용 |
|------|------|
| `pyproject.toml` | pytest, `pythonpath=src` |
| `src/boundary|control|entity/` | 빈 ECB 패키지 |
| `tests/boundary|control|entity/` | 빈 테스트 패키지 |
| `UnitConverter.py` | 시드 (마이그레이션 참고) |

## 3. docs

| 파일 | 내용 |
|------|------|
| `docs/PRD.md` v1.3 | FR/NFR/EXT, §12 TC, §13 아키텍처, **§7.1 OQ 가정** |
| `docs/TEST_PLAN.md` | (초기 D-02/U-01 → Report 02에서 U-IN/D-CNV로 재설계) |

### docs 통합 (삭제)

- `MOM_TEST.md` → PRD §1 + `prompting/01` (TDD 필수 아님)
- `SPEC.md` → PRD §7.1
- `TRACEABILITY.md`, `TEST_INVENTORY.md` → `TEST_PLAN.md`

**체인:** `PRD → TEST_PLAN → tests → src`

## 4. `.cursorrules`

- ECB: boundary → control → entity
- Dual-Track: Logic Mock 금지 / UI Mock 허용
- TDD Phase 게이트: RED(tests만), GREEN(src만), REFACTOR
- TC-FR-* 정본, RED ID는 TEST_PLAN (재설계 후 U-IN-*, D-CNV-*)
- PRD §7.1 OQ, Hook 전략(미구현)

## 5. AI Control

| 산출물 | 경로 |
|--------|------|
| Skill | `.cursor/skills/unit-converter-tdd/SKILL.md` |
| reference (1차→A안) | `.cursor/skills/unit-converter-tdd/reference.md` |
| Command | `.cursor/commands/tdd-red.md` |

### reference A안 (ID 충돌 해소)

- `D-001~013` **삭제** → TC별 시나리오 힌트 (별도 Test ID 없음)
- 이후 Report 02에서 **RED ID별 힌트**로 재정렬

## 6. Test ID 1차 정리 (재설계 전)

- 정본: `TC-{ReqID}` (11개)
- Alias: `D-02`↔TC-FR-02, `U-01`↔TC-FR-01 등 **1:1**
- 문제: `reference.md` D-001~013과 **번호·의미 충돌** → Report 02에서 해결

## 7. 세션 3 마무리 점검 (당시)

| 항목 | 결과 |
|------|------|
| RED 준비 | **부분 완료** |
| 잘 된 점 | PRD+TEST_PLAN, rules+Skill+Command, Harness |
| 부족 | 실패 pytest 1건 없음 |
| RED 진입 | TC-FR-02 (당시 D-02) → Report 02에서 **D-CNV-01**으로 변경 |
