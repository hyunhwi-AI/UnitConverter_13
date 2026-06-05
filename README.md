
## Unit Converter (Python)
![unit-converter](./unit-converter.jpg)

### Overview

- 사용자가 입력한 길이를 파싱해 meter-hub 기준으로 다른 단위로 변환·출력하는 CLI 프로그램.
- ECB(Entity · Control · Boundary) + Dual-Track TDD로 구현. 프로덕션 코드는 **저장소 루트** (`parser.py`, `workflows.py` 등).
- 새 단위는 `register_unit()` 등록(OCP)으로 추가. 변환·파싱·출력은 테스트로 검증.

**현재 상태 (Report 05 기준):** TDD **REFACTOR** 완료 (34 passed) · Golden Master 7쌍 회귀 없음 · Hook 미착수

진행 리포트: [`Report/03.REPORT.md`](./Report/03.REPORT.md) (RED) · [`Report/04.REPORT.md`](./Report/04.REPORT.md) (GREEN · Golden) · [`Report/05.REPORT.md`](./Report/05.REPORT.md) (REFACTOR)

### Mom Test 요약

> **한 줄 가설:** 미터 사용자가 해외로 치수를 보낼 때, 단위 실수 한 번에 돈과 2주를 잃기 때문에 매번 구글·확인 ritual을 돌린다 — 필요한 것은 “모든 단위 변환기”가 아니라 **“보내기 전 단위 검증”**이다.

#### 검증된 Pain (신뢰도 순)

| # | 상황 | 불편 | 비용 | 마지막 행동 |
|---|------|------|------|-------------|
| 1 | 해외 커스텀 가구 주문 | `m` 명시했으나 수신 측은 **피트** 기준 → 오배송 | **반품(큰 비용) + 2주 재대기** | 반품 처리 |
| 2 | 보고서 / 발표 (미·영 청중) | 미터법만으로는 청중이 이해 못 함 | Q&A에서 **1~2분** 당황 | 미리 피트·갤런 병기 |
| 3 | 영화 시청 | 피트 표기 → 미터 **감각** 없음 | **몰입 깨짐** | 핸드폰 검색 |
| 4 | 변환 프로그램 사용 | 한글·축약 입력 미인식 | **~10분** 헤맴 | 구글 fallback |

#### Core Jobs

| Job | 설명 | 우선순위 | 구현 (Test ID) |
|-----|------|----------|----------------|
| **A** | 보내기 전에 단위가 맞는지 확신 (해외 주문·사양) | **P0** | FR-06, FR-07 |
| **B** | 청중/상대가 이해하는 단위로 말하기 (보고·발표) | P1 | FR-08 |
| **C** | 소비 중 바로 감 잡기 (영화·기사) | P1 | FR-09 |
| **D** | 한글·축약으로 빠르게 입력 | P2 | FR-01, FR-01a~c |

상세 요구사항: [docs/PRD.md](./docs/PRD.md) · Test ID 레지스트리: [tests/manifest.json](./tests/manifest.json)

---

### 아키텍처 (루트 ECB)

| Layer | 모듈 | 역할 |
|-------|------|------|
| Entity | `models.py` | `ParsedInput`, `ConversionResult` |
| Control | `workflows.py` | `convert_input()` · `resolve_target_units()` (Entity만 import) |
| Boundary | `parser.py`, `validator.py`, `registry.py`, `converter.py`, `printer.py` | 파싱·검증·단위·변환·출력 |
| Composition root | `composition.py`, `UnitConverter.py` | Boundary→Control wiring · argv CLI |

`unit_converter/`는 ECB **참조 골격**만 (프로덕션 수정 없음).

---

### ECB + Dual-Track TDD · Golden Master

- Harness: [`docs/HARNESS.md`](./docs/HARNESS.md)
- Rule: [`.cursorrules`](./.cursorrules) · Skill: `@dual-track-ecb-tdd` · RED Command: `/tdd-red`

| Track | pytest | 경로 | 건수 |
|-------|--------|------|------|
| UI (customer) | `customer` | `tests/customer/` | 17 |
| Logic (developer) | `developer` + `ecb_*` | `tests/developer/{entity,control,boundary}/` | 10 |
| Golden Master | `golden` | `tests/customer/test_golden_master.py` | 7 |

**TDD 진행 (Report 03→04):** 전체 RED (27 failed) → Phase 1~4 GREEN (27 passed) → Golden Master (`*.argv.json` + `*.stdout` 7쌍, 34 passed 합계)

**Golden Master** (`tests/golden/`): CLI 입력·출력 스냅샷. REFACTOR 전 출력 기준점.

| Test ID | argv 예 (`*.argv.json`) |
|---------|-------------------------|
| FR-02 | `["meter:2.5"]` |
| FR-06 | `["1.8m", "--for", "US"]` |
| FR-07 | `["180cm", "--dual"]` |
| FR-08 | `["10m", "--for", "UK"]` |
| FR-09 | `["12feet"]` |
| FR-02-ext | `["meter:2.5", "--all"]` |
| EXT-03 | `["meter:2.5", "--format", "json"]` |

Golden stdout 갱신은 **사용자 승인 후** `--update-golden`만 사용 (`.cursorrules`).

---

### 실행

```bash
# 의존성
pip install pytest

# 대화형 (인자 없음)
python UnitConverter.py

# argv CLI
python UnitConverter.py "meter:2.5"
python UnitConverter.py "1.8m" --for US
python UnitConverter.py "180cm" --dual
python UnitConverter.py "10m" --for UK
python UnitConverter.py "meter:2.5" --all
python UnitConverter.py "meter:2.5" --format json

# 테스트
pytest                          # 전체 (34건)
pytest -m "customer and p0"     # UI P0
pytest -m developer             # Logic Track
pytest -m golden -v             # Golden Master만
pytest tests/customer/test_golden_master.py --update-golden   # stdout 갱신 (승인 후)

# 또는
scripts/run_dual_track.ps1 -Track p0
```

#### 입력 형식 (FR-01)

- `meter:2.5` · `100 m` · `1.8 미터` · `1.8m` · `180cm` · `12feet` 등

#### 기본 출력 (FR-02)

- 기본: **meter + feet** (yard 제외)
- 전 단위: `--all`
- 수신 측 경고: `--for US` · UK preset: `--for UK`
- 이중 표기: `--dual` (예: `180 cm (5.91 ft)`)

#### 출력 예 (`meter:2.5`)

```
2.5 meter = 2.5 meter
2.5 meter = 8.202 feet
```

---

### 기능 요약

| 구분 | 내용 | Test ID |
|------|------|---------|
| 유연 파싱 | colon·공백·한글·축약 | FR-01~01c |
| 검증 | 미등록 단위·음수·형식 오류 | FR-03~05 |
| 기본 변환 | meter-hub, feet/yard | FR-02 |
| Job A | US 경고, dual 표기 | FR-06, FR-07 |
| Job B/C | UK yard 우선, feet→m 강조 | FR-08, FR-09 |
| OCP | `register_unit()` | NFR-01, EXT-02 |
| 설정 | `config/units.json` 로드 | EXT-01 |
| 출력 | table / json | EXT-03 |
| SRP | Parser·Registry·Converter·Printer 분리 | NFR-02 |

---

### 품질 요구사항

- OCP: Converter 수정 없이 `register_unit()`으로 단위 추가
- SRP: ECB 레이어별 모듈 분리
- 입력 검증: 음수, 잘못된 형식, 미등록 단위 (`ValueError`)

### 추가 요구사항 (구현 상태)

- **설정 외부화** — `config/units.json` (비어 있으면 내장 비율 사용) ✅
- **동적 단위 등록** — `register_unit(name, meters_ratio, units)` ✅
- **출력 포맷** — `--format json` ✅ (csv는 CLI 옵션만, 미구현)

---

### 가상환경

```bash
python -m venv venv
venv\Scripts\activate          # Windows
# source venv/bin/activate       # macOS/Linux
python UnitConverter.py "meter:2.5"
deactivate
```

---

## 생성형 AI를 활용한 Activities (6 시간)

| # | Activity | 상태 (Report 04 누적) |
|---|----------|----------------------|
| 1 | 문제 코드 및 기본 요구사항 분석 (0.5h) | ✅ 완료 |
| 2 | 기본·품질 요구사항 구현 (2h) | ✅ GREEN + REFACTOR |
| 3 | TC 구현 (0.5h) | ✅ TDD 27 + Golden 7 (~95%) |
| 4 | 추가 요구사항 구현 (2h) | 🔄 Golden·OCP·json 등 부분 완료 |
| 5 | 회고 및 발표 (1h) | 🔄 Report 01~04 |

**AI 활용 흐름:** Mom Test → Test Plan (03) → 일괄 RED → Phase GREEN (04) → Golden Master → REFACTOR (05)

Transcript: [`Prompting/03.REPORT-prompting.md`](./Prompting/03.REPORT-prompting.md) · [`Prompting/04.REPORT-prompting.md`](./Prompting/04.REPORT-prompting.md) · [`Prompting/05.REPORT-prompting.md`](./Prompting/05.REPORT-prompting.md)
