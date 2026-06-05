# TDD GREEN — 선택한 테스트 1건 최소 구현

UnitConverter_01 Dual-Track TDD · GREEN 단계만 수행한다.

## 필수 선언

첫 줄에 반드시 아래 형식으로 선언한다.

```text
Phase: green | Layer: entity/control/boundary | Track: Logic/UI
```

코드 작성 **전** 상세 선언 예:

```text
Phase=GREEN, Layer=entity, Track=Logic, Req=FR-02, TC=TC-FR-02, RED ID=D-CNV-01
```

## 목적

* RED에서 실패 중인 **테스트 1건**을 통과시키기 위한 **최소 구현**만 작성한다.
* 한 번에 하나의 RED ID만 GREEN한다.
* `src/**` 구현 전까지 필요하면 **RED 보강**(스켈레톤 → AAA)을 수행한다.

## 전제 조건

* `docs/TEST_PLAN.md`에서 대상 RED ID 상태가 `red`인지 확인. `blocked`면 GREEN 중단.
* 대상 TC가 **실제 Arrange/Act/Assert**가 아니면 GREEN을 중단하지 않고 **RED 보강**부터 수행한다.

## RED 보강 (스켈레톤 → AAA)

`pytest.fail("RED: …")` 스켈레톤만 있을 때, `src/**` 구현 **전**에 수행한다.

1. **RED 보강 선언** — 보고에 `RED 보강: yes` 표시.
2. **대상 TC만** `tests/**`에서 `pytest.fail`을 제거하고 AAA 본문으로 교체.
   * Arrange / Act / Assert
   * Given/Then 주석·TC ID 주석 유지
   * assert 완화·skip/xfail 금지
3. pytest로 대상 테스트만 실행 → **실패** 확인.
4. 실패 이유가 **구현 없음**(ImportError·AssertionError 등)인지 확인.
5. RED 보강 완료 후 **`src/**` 최소 구현**으로 진행.

> RED 보강은 GREEN 구현 전 하위 단계이며, `/tdd-red`와 동일한 AAA 규칙을 따른다.

## 절차

1. **대상 RED ID 확인** — 사용자 지정 또는 `docs/TEST_PLAN.md` §TDD RED 권장 순서에서 **아직 green이 아닌 첫 1건** 선택.
2. `docs/PRD.md` §4·§12에서 Requirement ID(FR/NFR/EXT)와 Given/Then을 확인한다. OQ 가정은 §7.1.
3. `docs/TEST_PLAN.md`에서 Test ID(`TC-*`), RED ID, 테스트 파일 경로를 확인한다.
4. Layer와 Track을 선언한다.
5. **RED 실패 재확인** — 구현 전, 대상 테스트만 pytest 실행 → **실패** 확인 (이미 통과면 GREEN 불필요).
6. **RED 보강** — §RED 보강 참고. 스켈레톤이면 AAA로 교체 후 pytest 재실행.
7. **최소 구현 범위 선언** — 수정할 `src/{entity,control,boundary}/` 파일 목록을 코드 작성 전에 공개.
8. **최소 구현** — 해당 TC 통과에 필요한 코드만 작성.
   * ECB 의존 방향: boundary → control → entity
   * entity: I/O·CLI·print 금지
   * Logic Track: Domain Mock 금지
   * UI Track: 입출력 Mock 허용, **변환 결과 Mock 고정으로 domain 검증 생략 금지**
9. pytest로 해당 테스트만 실행한다.
10. 테스트가 **통과**하는지 확인한다.
11. **회귀 pytest** — 동일 Layer·Track 관련 테스트 묶음 실행 → 기존 green TC 유지 확인.
12. PRD §7.1·TEST_PLAN 슬라이드 9건 범위를 넘는 과잉 구현 없는지 확인한다.

## pytest 예시

```bash
# GREEN 전 — RED 실패 확인 (또는 RED 보강 후)
python -m pytest tests/entity/test_d_cnv_01.py -q

# GREEN 후 — 대상 TC 단건
python -m pytest tests/entity/test_d_cnv_01.py::test_d_cnv_01_feet_to_meter -v

# 회귀 — entity Layer
python -m pytest tests/entity/ -q

python -m pytest tests/boundary/test_u_in_03.py -q
python -m pytest tests/boundary/ -q
```

## 보고 형식

* Phase:
* Layer:
* Track:
* Requirement ID:
* Test ID:
* RED ID:
* RED 보강: (yes / no)
* 변경 파일:
* 실행한 pytest 명령:
* PASS 요약:
* 다음 단계:

## 금지

* RED 보강 **이후** `tests/**` 수정 금지
* RED 보강 시 **대상 TC 외** tests 수정 금지
* assert 완화·기대값 변경·skip/xfail 금지
* 대상 TC 통과에 불필요한 기능·파일 추가 금지
* 여러 RED ID를 한 번에 GREEN 금지
* REFACTOR (구조 개선만) 금지
* Logic Track에서 Domain Mock 금지
* entity에 boundary/control import 금지
* boundary에 변환 공식·비율 정의 금지
* TEST_PLAN `blocked`·슬라이드 9건 外 요구 구현 금지
