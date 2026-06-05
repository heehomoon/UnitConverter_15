# Export Transcript — 12

| 항목 | 내용 |
|------|------|
| **번호** | 12 |
| **프로젝트** | UnitConverter_15 |
| **세션** | 현재 채팅창 전체 (Refactor 진입 전 코드 스멜 리뷰 + Export) |
| **날짜** | 2026-06-05 |

---

## 세션 최종 산출물

| 산출물 | 경로 |
|--------|------|
| 코드 스멜 리뷰 (문서) | 본 Transcript · `Report/12-refactor-code-smell-review.md` |
| src/tests 변경 | **없음** (Ask 모드 — 리뷰만) |
| `/refactor-safe` 초안 | Prompt 1 Agent 응답에 포함 |

> **주의:** Refactor **미구현**. TEST_PLAN **미갱신**. git commit **미수행**.

---

## Prompt 1 — Refactor 진입 전 코드 스멜 리뷰

```
Refactor 단계 진입 전 코드 스멜 리뷰를 진행해줘.

주의:
코드 수정·파일 수정·commit은 하지 마.

전제 확인:
먼저 아래 명령 기준으로 전체 테스트가 PASS 상태인지 확인해야 한다고 가정하고 리뷰해.
python -m pytest tests/ -v

스캔 대상: src/, tests/

리뷰 관점:
- Long Method, Duplicated Code, Mysterious Name, Magic Number
- ECB 위반, Feature Envy, 테스트 중복/과한 구현

Unit Converter 기준 추가 점검:
- entity→boundary/control import 금지
- boundary 변환 계산 혼입 없음
- control 과다 책임 없음
- 변환 공식·비율 중복·if/else 분기·오류 계층·Golden 역할

Change Budget:
- 파일 ≤ 3, 클래스 ≤ 1, 메서드/함수 ≤ 3
- 테스트 기대값 변경 금지, 기능 추가 금지, public API 변경 금지

출력 형식:
- PASS 전제 확인, P0/P1/P2 표, Budget 내 후보 1~3
- 최우선 P0/P1 후보 1개, /refactor-safe 프롬프트 초안
```

### Agent 수행

1. **스캔 범위:** `src/` 12파일 · `tests/` 13파일 (smoke·golden·`_approval` 포함)
2. **TDD Skill** (`.cursor/skills/unit-converter-tdd/SKILL.md`) REFACTOR 절차·ECB 규칙 대조
3. **pytest:** Ask 모드 셸 출력 미확보 — Report 11 **12 passed** + 정적 분석으로 PASS 가정
4. **ECB 점검:** entity 순수 도메인 PASS; formatter→entity 직접 import는 P1 ECB 위반
5. **스멜 표** 작성 (P0 없음, P1 5건, P2 7건)
6. **Change Budget 후보 3건** + **1순위: `default_unit_ratios` → `get_ratios()` 위임**
7. **`/refactor-safe` Agent 모드 프롬프트 초안** 제공

### 주요 발견 (발췌)

**비율 3중복**

```python
# entity/registry.py
_DEFAULT_RATIOS = {"meter": 1.0, "feet": 3.28084, "yard": 1.09361}

# tests/conftest.py — unit_ratios fixture (동일)

# boundary/gui/main_window.py — default_unit_ratios() (동일)
```

**ECB — formatter가 control 우회**

```python
# boundary/formatter.py
from entity.converter import convert_all
```

**registry 격리 — reset 미사용**

```python
# entity/registry.py — reset_registry() 정의만 존재
# tests/entity/test_d_reg_01.py — register("cubit") 후 reset 없음
```

**Golden vs 계산 검증 분리 (PASS)**

- `test_u_out_01`: `approve()` + `len(lines) >= 3`
- `test_d_cnv_02`: `pytest.approx(8.20210)` — Golden이 계산 대체하지 않음

### pytest 전제

| 출처 | 결과 |
|------|------|
| Report 11 | `python -m pytest -v` → **12 passed** |
| 본 세션 (Ask) | pytest 재실행 출력 미확보 |
| Refactor 착수 전 | Agent 모드에서 **재실행 필수** |

### Change Budget 내 1순위 후보

```text
default_unit_ratios() 본문을 entity.registry.get_ratios() 위임으로 교체.
public API(default_unit_ratios export) 유지.
```

### `/refactor-safe` 초안 (요약)

```text
/refactor-safe
Phase=REFACTOR
전제: python -m pytest tests/ -v → 12 passed

작업 1: default_unit_ratios() → get_ratios() 위임 (main_window.py)
작업 2 (선택): conftest autouse reset_registry()
작업 3 (선택): Qt 미사용 import 제거

금지: orchestrator 추가, Golden/포맷 변경, converter 공식 변경
```

### Agent 응답 제약

- Ask 모드 — **코드·파일·commit 변경 없음**
- 과도한 Refactor 제안 배제 (orchestrator·OQ-1은 Budget 초과로 명시)

---

## Prompt 2 — Report · Export Transcript (Ask 모드)

```
Report 폴더에 현재 작성하고 있는 프롬프트 채팅창 전체 내용을 통해서 작업한 내용을 정리해서
01, 02 순서를 나타내는 이름을 붙여서 작성해주고,
prompting 폴더에 현재 작성하고 있는 프롬프트 채팅창 전체 내용을 Export Transcript를 해줘
```

### Agent 수행 (Ask)

- 다음 번호 **12** (Part L) 확인
- `Report/12-refactor-code-smell-review.md` 초안 작성
- `prompting/12-unit-converter-refactor-code-smell-review.md` Export 초안 제공
- Ask 모드로 **파일 직접 생성 불가** → Agent 모드 전환 안내

---

## Prompt 3 — Agent 모드 전환

```
전환했어
```

### Agent 수행

- `Report/12-refactor-code-smell-review.md` 생성
- `prompting/12-unit-converter-refactor-code-smell-review.md` 생성
- `Report/README.md` · `prompting/README.md` 목록 갱신

---

## 세션 타임라인

| 순서 | 사용자 | Agent |
|------|--------|-------|
| 1 | REFACTOR 전 스멜 리뷰 요청 (Budget·ECB·출력 형식 명시) | src/tests 스캔 · 스멜 표 · 후보 · `/refactor-safe` 초안 |
| 2 | Report 12 + prompting Export 요청 (Ask) | 초안 제공 · Agent 모드 안내 |
| 3 | Agent 모드 전환 | Report 12 · Transcript 12 · README 갱신 |

---

## 다음 단계 (권장)

1. `python -m pytest tests/ -v` → 12 passed 확인
2. `/refactor-safe` 로 후보 1 Refactor 실행
3. `docs/TEST_PLAN.md` 해당 TC 상태 `refactor` 갱신 (선택)
