---
name: unit-converter-tdd
description: UnitConverter_01 Dual-Track TDD · ECB 개발 시 Agent가 따를 절차
---

# Unit Converter Dual-Track TDD

UnitConverter_01에서 ECB(boundary → control → entity) 구조로 RED → GREEN → REFACTOR를 수행할 때 따른다.

## 1. 언제 이 Skill을 켜는지

- Unit Converter 기능을 **RED → GREEN → REFACTOR**로 개발할 때
- ECB 구조에서 **boundary / control / entity** 책임을 나눌 때
- **Logic Track**과 **UI Track**을 구분해 테스트를 작성할 때
- **PRD → TEST_PLAN → Test → Code** 추적성을 유지해야 할 때

참고: 요구·Given/Then=`docs/PRD.md`, Dual-Track RED=`docs/TEST_PLAN.md`, RED ID별 힌트=`reference.md`.

---

## 2. RED 단계 절차

1. **Requirement ID 확인** — `docs/PRD.md` §4·§12에서 FR/NFR/EXT·Given/Then 확인. `docs/TEST_PLAN.md`에서 `ready`/`blocked` 확인(`blocked`면 RED 중단).
2. **Test ID 선택** — 정본 `TC-{ReqID}`. RED ID는 TEST_PLAN Track A/B 표에서 선택 (`U-IN-*`, `D-CNV-*` 등). **`docs/TEST_PLAN.md`만** 기준.
3. **Track 선언** — Logic(entity/control) 또는 UI(boundary).
4. **Layer 선언** — boundary | control | entity 중 하나.
5. **실패 테스트 작성** — `tests/**/test_*`만 수정. 주석 `# TC-FR-02 | FR-02 | RED ID=D-CNV-02 | Given …`. **`src/**` 비즈니스 구현 금지**.
6. **pytest 실행** — 대상 TC만: `python -m pytest tests/entity/test_d_fr_02.py -k … -v` (경로는 Layer·TC에 맞게).
7. **실패 이유 기록** — AssertionError·ImportError 등 **기대된 실패**인지 명시. 통과하면 테스트가 RED 요건 미충족.

---

## 3. GREEN 단계 절차

1. **현재 실패 테스트 확인** — RED에서 기록한 TC·실패 메시지 재확인.
2. **최소 구현 범위 선언** — 수정할 `src/{boundary,control,entity}/` 파일 목록만 공개.
3. **비즈니스 로직 과잉 구현 금지** — 해당 TC 통과에 필요한 코드만. **`tests/**` 수정 금지**.
4. **테스트 통과 확인** — 대상 TC 단건 pytest → 통과 확인.
5. **전체 관련 pytest 실행** — 동일 Layer·Track 테스트 묶음 실행(회귀).
6. **PRD §7.1·TEST_PLAN 범위 확인** — OQ 가정·P0/P1·Mock 규칙을 넘는 구현(미요청 EXT, input() 대화형 등) 없는지 확인.
7. **완료 보고** — §8 형식으로 보고 후 REFACTOR 또는 다음 RED.

---

## 4. REFACTOR 단계 절차

1. **중복 제거** — 동일 변환식·비율 정의·파싱 로직 중복 제거.
2. **SRP 위반 확인** — Parser / Registry / Converter / Formatter / ConfigLoader 분리. entity에 I/O 없음.
3. **OCP 위반 확인** — 단위별 if-else·converter 분기 확장 없음. 등록만으로 단위 추가 가능한지.
4. **ECB import 방향 확인** — boundary → control → entity만. entity→boundary/control 금지.
5. **테스트 재실행** — `python -m pytest` **전체** suite. skip/xfail·assert 완화 없이 통과.
6. **변경 전후 의도 기록** — 무엇을 왜 옮겼는지(책임·의존 방향). 테스트·TC ID 불변.
7. **완료 보고** — §8 형식. TEST_PLAN 상태를 `refactor`로 갱신(해당 TC).

---

## 5. Logic Track vs UI Track

| Track | 대상 Layer | 테스트 ID | Mock 허용 여부 | 예시 |
|-------|------------|-----------|----------------|------|
| **Logic** | entity, control | `D-CNV-*`, `D-REG-*`, `D-CFG-*`, `D-NFR-*` (정본 `TC-*`) | **Domain Mock 금지** | `tests/entity/test_d_cnv_02.py` |
| **UI** | boundary | `U-IN-*`, `U-OUT-*`, `U-FMT-*` (정본 `TC-*`) | **CLI/Input/Output Mock 허용** | `tests/boundary/test_u_in_04.py` |

- Logic: I/O 없이 실행. entity Mock으로 BR-01 검증 우회 **금지**.
- UI: boundary 중심. control Mock 가능. **변환 결과를 Mock 고정해 domain 검증 생략 금지**.

---

## 6. ECB · Mock · Error 규칙

- **의존 방향**: boundary → control → entity 만 허용.
- **entity**: boundary/control import 금지. 순수 도메인·변환 계산·UnitRegistry만.
- **control**: boundary에 의존하지 않음. 변환·등록·설정 로드 **흐름 조율**만.
- **boundary**: 입력 파싱, 출력 포맷(table/json/csv), 사용자 메시지. **변환 공식·비율 정의 금지**.
- **Logic Track**: Domain Mock 금지.
- **UI Track**: 입출력 Mock 허용.
- **오류 처리**: 잘못된 형식(`:` 없음, 비숫자), **음수**, **미등록 단위** — boundary/control에서 명확히 거부, **변환 0건**.
- **entity에 CLI·print·stdout 로직 금지**.

---

## 7. Test/Review Loop

| 시점 | pytest 범위 |
|------|----------------|
| RED 작성 후 | **해당 테스트만** |
| GREEN 구현 후 | **해당 TC + 관련 Layer** 테스트 |
| REFACTOR 후 | **전체** `python -m pytest` |

**금지**

- skip / xfail
- assert 완화(조건 느슨하게·tol 키우기)
- 구현에 맞춰 **기대값만** 바꿔 통과시키기

**필수**

- 소수 비교: `pytest.approx(..., rel=1e-4)` (PRD §7.1 OQ-1)
- Phase 종료마다 실행 명령·passed/failed 보고

---

## 8. 완료 보고 항목

매 Phase 종료 시 아래를 한국어로 보고한다.

| 항목 | 예 |
|------|-----|
| Phase | RED / GREEN / REFACTOR |
| Track | Logic / UI |
| Layer | entity |
| Requirement ID | FR-02 |
| Test ID | TC-FR-02 (RED ID=D-CNV-02) |
| 수정 파일 | `tests/entity/test_d_cnv_02.py` |
| 실행한 pytest 명령 | `python -m pytest tests/entity/test_d_cnv_02.py -v` |
| 결과 | 1 failed — expected RED / 1 passed |
| 다음 단계 | GREEN: `src/entity/` Converter 최소 구현 |

코드 작성 **전** 선언 예:

```text
Phase=RED, Layer=entity, Track=Logic, Req=FR-02, TC=TC-FR-02, RED ID=D-CNV-02
```
