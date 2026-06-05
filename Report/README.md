# Report — 세션 작업 요약

UnitConverter_15 Cursor 세션별 **작업 정리(Report)** 와 `prompting/` **Export Transcript**는 **동일 번호(NN)** 로 짝을 이룬다.

> **범위:** 본 저장소(UnitConverter_15) TDD·문서화 세션만 기록. PR 리뷰 등 **외부 저장소 작업은 Report/prompting에 포함하지 않는다.**

## 번호 규칙

| 항목 | 규칙 |
|------|------|
| 접두 번호 | `01`, `02`, … — **본 저장소 세션 Export 순서**. 건너뛰지 않음 |
| Report 파일명 | `NN-{주제-키워드}.md` |
| Transcript 파일명 | `NN-unit-converter-{주제-키워드}.md` |
| Part A~H | 본 저장소 TDD·문서 주선 진행 단계 |

## Part 대응

| Part | Report | 범위 |
|------|--------|------|
| A | 01 | Harness · Docs · AI Control |
| B | 02 | TEST_PLAN Dual-Track RED 재설계 |
| C | 03 | `/red-test-plan` D-CNV-01 · U-IN-04 |
| D | 04 | `/red-skeleton` D-CNV-01 |
| E | 05 | `/red-skeleton` ready RED 일괄 (11건) |
| F | 06 | 슬라이드 RED 9건 정렬 · 문서 동기화 |
| G | 07 | `/tdd-green` Cursor Command |
| H | 08 | `/tdd-green` RED 보강 · D-CNV-01 GREEN 착수 (미완) |
| I | 09 | 슬라이드 RED **9건 일괄 GREEN** |
| J | 10 | GREEN 재검증 · **U-OUT-01 Golden Master** |
| K | 11 | **PyQt6 GUI · 스모크 테스트** |
| L | 12 | **Refactor 진입 전 코드 스멜 리뷰** |
| M | 13 | **Safe REFACTOR · Duplicated Code SSOT** |

## 현재 목록

| # | Report | Transcript | 주제 |
|---|--------|------------|------|
| 01 | [01-session3-harness-docs-ai-control.md](./01-session3-harness-docs-ai-control.md) | [prompting/01-…](../prompting/01-unit-converter-prd-mom-test-architecture.md) | Harness · PRD · rules · Skill |
| 02 | [02-test-plan-dual-track-red-redesign.md](./02-test-plan-dual-track-red-redesign.md) | [prompting/02-…](../prompting/02-unit-converter-session3-ecb-tdd-control.md) | TEST_PLAN 재설계 |
| 03 | [03-red-test-plan-d-cnv-01-u-in-04.md](./03-red-test-plan-d-cnv-01-u-in-04.md) | [prompting/03-…](../prompting/03-unit-converter-red-test-plan-dual-track.md) | RED test plan |
| 04 | [04-red-skeleton-d-cnv-01.md](./04-red-skeleton-d-cnv-01.md) | [prompting/04-…](../prompting/04-unit-converter-red-skeleton-d-cnv-01.md) | RED skeleton D-CNV-01 |
| 05 | [05-red-skeleton-all-ready-red.md](./05-red-skeleton-all-ready-red.md) | [prompting/05-…](../prompting/05-unit-converter-red-skeleton-all-ready-red.md) | RED skeleton 11건 |
| 06 | [06-slide-red-scope-alignment.md](./06-slide-red-scope-alignment.md) | [prompting/06-…](../prompting/06-unit-converter-slide-red-scope-alignment.md) | 슬라이드 9건 정렬 |
| 07 | [07-tdd-green-command.md](./07-tdd-green-command.md) | [prompting/07-…](../prompting/07-unit-converter-tdd-green-command.md) | `/tdd-green` Command |
| 08 | [08-tdd-green-red-reinforcement-d-cnv-01.md](./08-tdd-green-red-reinforcement-d-cnv-01.md) | [prompting/08-…](../prompting/08-unit-converter-tdd-green-red-reinforcement-d-cnv-01.md) | RED 보강 · D-CNV-01 GREEN (미완) |
| 09 | [09-green-all-nine-red-ids.md](./09-green-all-nine-red-ids.md) | [prompting/09-…](../prompting/09-unit-converter-green-all-nine-red-ids.md) | 슬라이드 RED 9건 일괄 GREEN |
| 10 | [10-green-golden-master-u-out-01.md](./10-green-golden-master-u-out-01.md) | [prompting/10-…](../prompting/10-unit-converter-green-golden-master-u-out-01.md) | U-OUT-01 Golden Master |
| 11 | [11-pyqt-smoke-tests.md](./11-pyqt-smoke-tests.md) | [prompting/11-…](../prompting/11-unit-converter-pyqt-smoke-tests.md) | PyQt6 GUI · 스모크 테스트 |
| 12 | [12-refactor-code-smell-review.md](./12-refactor-code-smell-review.md) | [prompting/12-…](../prompting/12-unit-converter-refactor-code-smell-review.md) | Refactor 진입 전 코드 스멜 리뷰 |
| 13 | [13-refactor-duplicated-code-ssot.md](./13-refactor-duplicated-code-ssot.md) | [prompting/13-…](../prompting/13-unit-converter-refactor-duplicated-code-ssot.md) | Safe REFACTOR · Duplicated Code SSOT |

## 다음 Export 시

1. `Report/` · `prompting/` 에서 `NN` 최대값 확인
2. `NN+1` 로 Report · Transcript 쌍 생성
3. 본 README · `prompting/README.md` 목록 갱신
4. Part M 이후 본선 세션은 **Part N** … 순서 부여
