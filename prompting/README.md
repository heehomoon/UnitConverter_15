# Prompting / Export Transcripts

이 폴더에는 Cursor 세션에서 **Export Transcript** 한 프롬프트·대화 요약을 저장합니다.

> Report 요약·번호 규칙: [`Report/README.md`](../Report/README.md)  
> **범위:** UnitConverter_15 본 저장소 세션만. PR 리뷰 등 외부 작업은 **미포함**.

## 파일 명명 규칙

| 항목 | 규칙 |
|------|------|
| 접두 번호 | `01`, `02`, `03`, … (2자리, 세션 추가 시 +1) |
| 파일명 | `NN-{주제-키워드}.md` |
| 예시 | `01-unit-converter-prd-mom-test-architecture.md` |

## 현재 목록

| # | 파일 | 주제 |
|---|------|------|
| 01 | [01-unit-converter-prd-mom-test-architecture.md](./01-unit-converter-prd-mom-test-architecture.md) | 시드 분석, Mom Test, PRD, 테스트 추적표, 아키텍처, `docs/PRD.md` |
| 02 | [02-unit-converter-session3-ecb-tdd-control.md](./02-unit-converter-session3-ecb-tdd-control.md) | Harness, rules, docs, Skill, Command, ID, 세션3, Dual-Track RED TEST_PLAN 재설계 |
| 03 | [03-unit-converter-red-test-plan-dual-track.md](./03-unit-converter-red-test-plan-dual-track.md) | `/red-test-plan` D-CNV-01 (Logic) · U-IN-04 (UI) RED 설계표, Export |
| 04 | [04-unit-converter-red-skeleton-d-cnv-01.md](./04-unit-converter-red-skeleton-d-cnv-01.md) | `/red-skeleton` D-CNV-01 RED 스켈레톤, conftest, pytest 1 failed, Export |
| 05 | [05-unit-converter-red-skeleton-all-ready-red.md](./05-unit-converter-red-skeleton-all-ready-red.md) | `/red-skeleton` 나머지 ready RED 10건 일괄, pytest 11 failed, Export |
| 06 | [06-unit-converter-slide-red-scope-alignment.md](./06-unit-converter-slide-red-scope-alignment.md) | 슬라이드 RED表 9건 범위 정렬, tests·TEST_PLAN·Skill 동기화, Export |
| 07 | [07-unit-converter-tdd-green-command.md](./07-unit-converter-tdd-green-command.md) | `/tdd-green` Cursor Command 설계·작성, Export |
| 08 | [08-unit-converter-tdd-green-red-reinforcement-d-cnv-01.md](./08-unit-converter-tdd-green-red-reinforcement-d-cnv-01.md) | `/tdd-green` RED 보강 + D-CNV-01 GREEN 착수 (import 미완), Export |
| 09 | [09-unit-converter-green-all-nine-red-ids.md](./09-unit-converter-green-all-nine-red-ids.md) | 슬라이드 RED 9건 일괄 GREEN, pytest 9 passed, Export |
| 10 | [10-unit-converter-green-golden-master-u-out-01.md](./10-unit-converter-green-golden-master-u-out-01.md) | GREEN 재검증 + U-OUT-01 Golden Master, Export |
| 11 | [11-unit-converter-pyqt-smoke-tests.md](./11-unit-converter-pyqt-smoke-tests.md) | PyQt6 GUI + pytest-qt 스모크 3건, Export |
| 12 | [12-unit-converter-refactor-code-smell-review.md](./12-unit-converter-refactor-code-smell-review.md) | REFACTOR 전 스멜 리뷰, Change Budget 후보, Export |
| 13 | [13-unit-converter-refactor-duplicated-code-ssot.md](./13-unit-converter-refactor-duplicated-code-ssot.md) | Safe REFACTOR 3단계, 비율 SSOT, Golden 유지, Export |

## 다음 Export 시

1. `prompting/` 에 기존 `NN` 최대값 확인
2. `NN+1` 로 새 markdown 생성
3. 본 README 「현재 목록」 테이블에 한 줄 추가
