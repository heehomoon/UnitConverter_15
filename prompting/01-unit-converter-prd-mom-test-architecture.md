# Export Transcript — 01

| 항목 | 내용 |
|------|------|
| **번호** | 01 |
| **프로젝트** | UnitConverter_15 |
| **세션 주제** | 시드 분석 · Mom Test · PRD · 테스트 추적표 · 목표 아키텍처 · docs/PRD.md |
| **보낸 날짜** | 2026-06-05 |
| **Transcript ID** | `28d21636-56c8-4139-9bfa-9caacf2df3f0` |

---

## 세션 산출물

| 산출물 | 경로 |
|--------|------|
| PRD v1.2 | `docs/PRD.md` |
| Mom Test 종합 | 본 transcript § Prompt 3 응답 요약 |
| 테스트 추적 | `docs/PRD.md` §12 (`TC-FR-01` … `TC-EXT-03`) |
| 목표 아키텍처 | `docs/PRD.md` §13 |

---

## Prompt 1 — 시드코드 분석

**Role / Context**

```
너는 시니어 소프트웨어 아키텍트이자 TDD 코치다.

현재 프로젝트의 시드코드를 분석해줘.
```

**핵심 결과**

- `UnitConverter.py` 단일 파일, 테스트·패키지 없음
- meter 기준 2단계 변환은 README와 일치, OCP/SRP/I/O 결합 미충족
- TDD 로드맵(Phase A~D), 첫 Red 후보(음수, 반올림, feet↔yard) 제안

---

## Prompt 2 — Mom Test 인터뷰 (STEP1)

**Role / Rules**

```
UnitConverter_STEP1 — Mom Test 인터뷰를 진행해.

너는 Rob Fitzpatrick의 Mom Test 방식으로 인터뷰하는 스타트업 멘토다.

나는 길이 단위 변환(Unit Conversion) 문제를 실제로 다뤄본 사람 역할이다.

목적:
* 솔루션 아이디어를 검증하는 것이 아니다.
* 실제로 발생했던 불편, 실수, 시간 낭비, 검증 비용을 찾는 것이다.
* 프로그램이나 기능 이야기가 아니라 실제 행동과 경험을 파악하는 것이다.

규칙:
1. 한 번에 질문 1개만 한다.
2. 과거 경험만 질문한다.
3. 미래 가정 질문 금지.
4. "이 기능 필요해?", "이 프로그램 쓰겠어?", "TDD 하면 어때?" 같은 질문 금지.
5. "마지막으로 ~했을 때", "얼마나 걸렸어?", "어디서 실수했어?", "어떻게 확인했어?" 형태로 질문한다.
6. 내가 솔루션을 제안하면 "그건 나중 이야기고"라고 말한 후 실제 불편을 다시 질문한다.
7. 답변이 모호하면 추궁 질문은 최대 1개만 한다.
8. 절대 해결책을 제안하지 않는다.

먼저 질문 1개만 해.
솔루션 언급 금지.
```

**인터뷰 Q&A (요약)**

| # | 멘토 질문 | 응답 요약 |
|---|-----------|-----------|
| 1 | 가장 최근 길이 단위 변환이 필요했을 때 무슨 일? | 지난주 과제, feet → meter |
| 2 | 처음부터 끝까지 한 순서? | 인터넷 공식 검색·계산, yard까지 검증에 오래 걸림 |
| 3 | 어떤 방법으로 맞는지 확인? | 계산기 곱셈 + 인터넷 변환 비교 |
| 4 | 값이 다르게 나온 적? | 항상 같음, 번거로움 |
| 5 | 변환·계산 자체 시간? | 계산 빠름, 브라우저·검색·입력 등 **10분** |
| 6 | 10분 중 가장 오래 걸린 단계? | 단위마다 **다시 검색** |
| 7 | 검색 횟수? | **100번** (추궁: 진짜 그 정도) |

**인터뷰 종료 후 요청**

```
Mom Test 인터뷰 종료.

지금까지 인터뷰 전체 내용을 기반으로:
1. 표면 문제
2. 진짜 문제
3. 사용자가 지불하고 있는 비용(시간/실수/검증)
4. Problem Statement
5. PRD에 들어갈 핵심 요구사항
```

**핵심 결과**

- 진짜 문제: 단위마다 워크플로 끊김, 이중 검증 번거로움, 한 입력→다단위 결과 부재
- Must: R1~R4 (일괄 출력, 고정 비율, meter 기준, 단일 출력 세트)

---

## Prompt 3 — PRD 작성

```
@README.md MomTest, 첨부 파일 참고하여 Product Requirement Document(PRD)를 작성해줘.

구현 방법은 제외하고
무엇을 해야 하는지만 정의해줘.

Markdown 형식으로 작성해줘.
```

**첨부:** PRD Summary 슬라이드 (입력 `unit:value`, meter/feet/yard, OCP/SRP, EXT 설정·동적등록·format, CLI 예시)

**핵심 결과:** PRD v1.0 초안 (배경, FR/NFR, 수용기준, OQ)

---

## Prompt 4 — 테스트 추적표 추가

```
PRD → 테스트추적표
모든FR / NFR 에테스트ID 를1:1 로매핑한다—개념(PRD)에서코드(Test)까지추적가능하게

위 내용도 추가해줘
```

**첨부:** PRD→테스트 추적표 슬라이드 (FR-01~05, NFR-01~02, EXT-01~03, Given/Then)

**핵심 결과**

- 요구 ID: FR-01~05, NFR-01~03, EXT-01~03
- 테스트 ID: `TC-{요구ID}` 11건 1:1
- §12 추적표, §12.8 DoD 체크리스트

---

## Prompt 5 — 목표 아키텍처 반영

```
위 목표 아키텍처도 반영해줘
```

**첨부:** Target Architecture 슬라이드 (`unit_converter/` domain·infra·app·cli·tests, OCP/SRP, Track A/B)

**핵심 결과:** PRD v1.2 §13 (패키지 구조, 컴포넌트 책임, OCP 규칙, Track A/B, ARCH-AC)

---

## Prompt 6 — PRD 파일 생성

```
위 내용을 docs/PRD.md 로 만들어줘
```

**핵심 결과:** `docs/PRD.md` 생성 (v1.2 통합본)

---

## Prompt 7 — Transcript Export (본 파일)

```
프롬프트는 Export Transcript 해서 propmting 폴더에 적절한 이름으로 넣어줘
이름은 01 이런식으로 시작하고 ,앞으로 추가할 때마나 01, 02 이런식으로 증가해야해
```

---

## 번호 규칙 (다음 Export용)

| 규칙 | 설명 |
|------|------|
| 파일명 | `NN-{주제-키워드}.md` (예: `02-implementation-tdd.md`) |
| NN | 2자리 증가: 01, 02, 03, … |
| 폴더 | `prompting/` |
| 내용 | 사용자 프롬프트 원문 + 세션 산출물 + Q&A/결과 요약 |

---

## 재사용 프롬프트 템플릿

### Mom Test (STEP1)

```
UnitConverter_STEP1 — Mom Test 인터뷰를 진행해.
[규칙 1~8 동일]
먼저 질문 1개만 해. 솔루션 언급 금지.
```

### PRD + 추적표

```
@README.md MomTest, 첨부 PRD Summary 참고하여 PRD 작성.
구현 방법 제외, Markdown.
FR/NFR/EXT ↔ TC-* 1:1 테스트 추적표 포함.
```

### 아키텍처 반영

```
목표 아키텍처(unit_converter 패키지, OCP/SRP, Track A/B)를 PRD §13에 반영.
```
