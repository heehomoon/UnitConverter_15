# TDD RED — 실패 테스트 먼저

UnitConverter_01 Dual-Track TDD · RED 단계만 수행한다.

## 필수 선언

첫 줄에 반드시 아래 형식으로 선언한다.

```text
Phase: red | Layer: entity/control/boundary | Track: Logic/UI
```

## 목적

* 구현 전에 실패하는 테스트를 먼저 작성한다.
* 한 번에 하나의 요구사항만 검증한다.
* RED 단계에서는 `src/` 코드를 수정하지 않는다.

## 절차

1. `docs/PRD.md` §4·§12에서 Requirement ID(FR/NFR/EXT)와 Given/Then을 확인한다. OQ 가정은 §7.1.
2. `docs/TEST_PLAN.md`에서 Test ID(`TC-*`), RED ID(`U-IN-*`/`D-CNV-*` 등), `ready`/`blocked` 선택. `blocked`면 RED 중단.
3. Layer와 Track을 선언한다.
4. AAA 패턴으로 테스트를 작성한다.
   * Arrange
   * Act
   * Assert
5. pytest로 해당 테스트만 실행한다.
6. 테스트가 실패하는지 확인한다.
7. 실패 이유가 “아직 구현이 없기 때문”인지 확인한다.

테스트 주석 예:

```python
# TC-FR-02 | FR-02 | RED ID=D-CNV-02 | Given 2.5 meter Then feet≈8.20210
```

## pytest 예시

```bash
python -m pytest tests/entity/test_d_cnv_02.py -q
python -m pytest tests/boundary/test_u_in_03.py -q
python -m pytest tests/boundary/test_u_out_01.py -q
```

## 보고 형식

* Phase:
* Layer:
* Track:
* Requirement ID:
* Test ID:
* RED ID:
* 변경 파일:
* 실행한 pytest 명령:
* FAIL 요약:
* 다음 단계:

## 금지

* `src/` 파일 수정 금지
* 구현 코드 작성 금지
* 테스트 통과를 위한 우회 금지
* assert 완화 금지
* skip/xfail 사용 금지
* Logic Track에서 Domain Mock 금지
* 여러 요구사항을 한 테스트에 섞기 금지
* 기대값을 임의로 낮추기 금지
