# TC별 시나리오 힌트 (RED ID 기준)

> **정본:** `TC-{ReqID}`. **RED 설계표:** `docs/TEST_PLAN.md` (슬라이드 9건). **Given/Then:** `docs/PRD.md` §12.

## Track B — Logic

### D-CNV-01 (TC-FR-02)
- `to_meter`: 1 feet → ≈0.3048 m

### D-CNV-02 (TC-FR-02)
- `convert_all`: 2.5 meter → feet ≈8.20210 (5자리, RED表)

### D-CNV-03 (TC-FR-02)
- feet 입력 → yard = meter 경유 (BR-02)

### D-REG-01 (TC-EXT-02)
- cubit 0.4572 m 등록 후 변환 가능

### D-CFG-01 (TC-EXT-01)
- 깨진 JSON → ConfigError

## Track A — UI

### U-IN-01, U-IN-02 (TC-FR-05)
- `""`, `meter` → 형식 오류

### U-IN-03 (TC-FR-04)
- `meter:-1` → 음수 거부

### U-OUT-01 (TC-FR-02)
- `meter:2.5` → 3줄+ table (OQ-2: 동일 단위 줄 포함 가능)

## 범위外 (PRD only — 슬라이드 RED表 外)

- U-IN-04 (TC-FR-01): `meter:2.5` 파싱
- U-IN-05 (TC-FR-03): `cubit:1` 미등록
- D-NFR-01 (TC-NFR-01): inch OCP
- D-NFR-02 (TC-NFR-02): SRP 모듈 분리
- U-FMT-01 (TC-EXT-03): `--format table|json|csv`
