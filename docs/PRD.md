# Unit Converter — Product Requirements Document (PRD)

> **Version:** 1.0  
> **Last updated:** 2026-06-05  
> **Status:** Mom Test 검증 반영

---

## 1. 한 줄 가설 (Elevator Pitch)

> **미터 사용자가 해외로 치수를 보낼 때, 단위 실수 한 번에 돈과 2주를 잃기 때문에 매번 구글·확인 ritual을 돌린다 — 필요한 것은 “모든 단위 변환기”가 아니라 “보내기 전 단위 검증”이다.**

---

## 2. Mom Test 요약

### 2.1 검증된 Pain (신뢰도 순)

| # | 상황 | 불편 | 비용 | 마지막 행동 |
|---|------|------|------|-------------|
| 1 | 해외 커스텀 가구 주문 | `m` 명시했으나 수신 측은 **피트** 기준 → 오배송 | **반품(큰 비용) + 2주 재대기** | 반품 처리 |
| 2 | 보고서 / 발표 (미·영 청중) | 미터법만으로는 청중이 이해 못 함 | Q&A에서 **1~2분** 당황 | 미리 피트·갤런 병기 |
| 3 | 영화 시청 | 피트 표기 → 미터 **감각** 없음 | **몰입 깨짐** | 핸드폰 검색 |
| 4 | 변환 프로그램 사용 | 한글·축약 입력 미인식 | **~10분** 헤맴 | 구글 fallback |

### 2.2 행동 변화 (Pain = 진짜의 신호)

가구 사고 이후 사용자는 매번 다음 **ritual**을 수행한다:

1. 구글로 미터 → 피트 변환
2. 메일/사양에 `m`과 `ft` **둘 다** 기재
3. 업체에 “피트 기준 맞죠?” **재확인**

→ Pain은 “변환기 부재”가 아니라 **“실수 비용이 커서 수동 안전장치를 반복”**하는 것.

### 2.3 경쟁자

| 대안 | 강점 | 약점 |
|------|------|------|
| **구글 검색** | 한글·자연어 입력, 즉시 결과 | Job A(보내기 전 검증) 미지원, ritual 분산 |
| **기존 CLI 변환기** | 정확한 계산 | 입력 형식 빡빡 (`100 meter`만), 경고 없음 |

**제품이 이겨야 하는 조건:** Job A에서 ritual 3단계 → **1단계**로 축소.

---

## 3. Jobs & Personas

### 3.1 Core Jobs (우선순위)

| ID | Job | 설명 | Pain 우선순위 |
|----|-----|------|---------------|
| **Job A** | 보내기 전에 단위가 맞는지 확신 | 해외 주문·사양 메일·치수 전달 | **P0** |
| **Job B** | 청중/상대가 이해하는 단위로 말하기 | 보고서·발표·Q&A | **P1** |
| **Job C** | 소비 중 바로 감 잡기 | 영화·기사·영상 속 단위 | **P1** |
| **Job D** | 내 말(한글·축약)로 빠르게 입력 | Job A·B를 돕는 수단 | **P2** (Job A와 연결 시 P0) |

### 3.2 Persona

**“미터 네이티브, 글로벌 접점 보유”**

- 일상·업무는 **미터법** 기준
- 영화(미국), 보고(미·영 청중), 해외 주문(피트) 등 **야드·파운드 세계**와 자주 접촉
- Workaround: 핸드폰 **구글 검색** (이미 “충분히 나쁘지 않은” 대안 존재)

---

## 4. 제품 목표

### 4.1 Must Have (Pain 기반)

- 유연한 입력 파싱 (한글·축약·다양한 구분자)
- **기본 출력:** 입력 단위 → **미터 + 피트** (Job A·B·C 공통)
- **주문/사양 모드:** 수신 측 단위와 불일치 시 **경고 + 양쪽 단위 출력**
- 입력 검증 (음수, 형식 오류, 미등록 단위)

### 4.2 Should Have (과제·확장)

- OCP/SRP 아키텍처 (Parser, Registry, Converter, Printer 분리)
- `units.json` 설정 외부화
- 동적 단위 등록
- `--format` 출력 (json / csv / table)
- `--all` 전 단위 출력

### 4.3 Won't Have (v1)

- 웹 UI / 모바일 앱
- 실시간 환율·무게·부피 전 카테고리 (v1은 **길이** 중심)
- 업체 API 자동 연동

---

## 5. Functional Requirements

### 5.1 P0 — Job A: 보내기 전 단위 검증

| ID | 요구사항 | Given | Then | P |
|----|----------|-------|------|---|
| **FR-01** | **유연 파싱** | `180cm`, `1.8미터`, `meter:2.5`, `6 feet`, `100 m` | value·unit 정상 추출 | P0 |
| **FR-02** | **기본 이중 출력** | `180cm` 입력 | meter·feet **2개** 우선 출력 (yard는 `--all` 또는 옵션) | P0 |
| **FR-06** | **수신 측 단위 경고** | `--for US` + `1.8m` 입력 | ⚠️ “수신 측 ft 기준, m로 입력됨” + **ft 값 함께** 출력 | P0 |
| **FR-07** | **이중 단위 출력** | `--dual` 또는 Job A 모드 | `1.8 m (5.91 ft)` 형태로 **동시 표기** | P0 |
| **FR-03** | 미등록 단위 | `cubit:1` | 명확한 에러 메시지 | P0 |
| **FR-04** | 음수 거부 | `meter:-1` | 거부 또는 예외 | P0 |
| **FR-05** | 형식 오류 | `meter / abc` | 형식 에러 메시지 | P0 |

### 5.2 P1 — Job B·C: 청중 맞춤 · 빠른 감각

| ID | 요구사항 | Given | Then | P |
|----|----------|-------|------|---|
| **FR-08** | **청중 preset** | `--for US` / `--for UK` | US=feet, UK=yard 등 **기본 출력 단위** preset | P1 |
| **FR-09** | **1방향 빠른 변환** | `12feet` (Job C) | **미터 1개**만 강조 출력 (`≈ 3.66 m`) | P1 |
| **FR-02-ext** | 전 단위 출력 | `--all` + `meter:2.5` | feet, yard 등 **모든** 등록 단위 출력 | P1 |

### 5.3 P2 — Job D: 입력 편의 (FR-01 상세)

| ID | 요구사항 | Given | Then | P |
|----|----------|-------|------|---|
| **FR-01a** | 축약어 | `100 m`, `100 ft`, `100 yd` | 정상 인식 | P2 |
| **FR-01b** | 한글 단위 | `100 미터`, `100 피트`, `100 야드` | 정상 인식 | P2 |
| **FR-01c** | 공백·구분자 | `100 meter`, `meter:2.5`, `100meter` | 정상 인식 | P2 |

> **Note:** FR-01a~c는 FR-01의 세부. Job A funnel(가구 메일 작성)과 연결되면 **P0로 승격**.

---

## 6. Non-Functional Requirements

| ID | 요구사항 | Given | Then | P |
|----|----------|-------|------|---|
| **NFR-01** | OCP | `inch` 단위 추가 | 기존 Converter 코드 **수정 없이** 등록만으로 추가 | P0 |
| **NFR-02** | SRP | — | **Parser**, **Registry**, **Converter**, **Printer** 분리 | P0 |
| **NFR-03** | 구글 대비 속도 | CLI 1회 실행 | 입력~출력 **3초 이내** (ritual 단축) | P1 |
| **NFR-04** | 테스트 가능성 | 각 FR | 1:1 **Test ID** 매핑 (아래 §8) | P0 |

---

## 7. Extension Requirements

| ID | 요구사항 | Given | Then | P |
|----|----------|-------|------|---|
| **EXT-01** | 설정 외부화 | `units.json` 존재 | 변환 비율 파일에서 로드 | P1 |
| **EXT-02** | 동적 등록 | `1 cubit = 0.4572 m` 등록 | 즉시 변환 가능 | P1 |
| **EXT-03** | 출력 포맷 | `--format json\|csv\|table` | 지정 포맷으로 출력 | P2 |

---

## 8. 테스트 추적표 (PRD → Test ID)

| ID | 요구 | Given | Then | P |
|----|------|-------|------|---|
| FR-01 | 파싱 | `meter:2.5` | value=2.5, unit=meter | P0 |
| FR-01a | 축약 파싱 | `100 m` | value=100, unit=meter | P2 |
| FR-01b | 한글 파싱 | `1.8 미터` | value=1.8, unit=meter | P2 |
| FR-02 | 기본 이중 출력 | `meter:2.5` | meter·feet 출력 (yard는 `--all`) | P0 |
| FR-02-ext | 전 단위 출력 | `--all` + `meter:2.5` | feet≈8.20, yard≈2.73 등 | P1 |
| FR-03 | 미등록 단위 | `cubit:1` | 명확한 에러 | P0 |
| FR-04 | 음수 | `meter:-1` | 거부/예외 | P0 |
| FR-05 | 형식 오류 | `meter / abc` | 형식 에러 | P0 |
| FR-06 | 수신 측 경고 | `--for US` + `1.8m` | ft 불일치 경고 + ft 값 | P0 |
| FR-07 | 이중 표기 | `--dual` + `180cm` | `180 cm (5.91 ft)` | P0 |
| FR-08 | 청중 preset | `--for UK` + `10m` | yard 우선 출력 | P1 |
| FR-09 | 1방향 감각 | `12feet` | `≈ 3.66 m` 강조 | P1 |
| NFR-01 | OCP | inch 추가 | Converter 수정 없음 | P0 |
| NFR-02 | SRP | — | 4컴포넌트 분리 | P0 |
| EXT-01 | units.json | 파일 로드 | 비율 반영 | P1 |
| EXT-02 | 동적 등록 | cubit 등록 | 즉시 변환 | P1 |
| EXT-03 | 출력 포맷 | `--format json` | JSON 출력 | P2 |

---

## 9. 사용자 시나리오

### 9.1 [P0] 해외 가구 치수 메일

```
Given  사용자가 해외 업체에 가구 치수를 보내려 함
  And  업체는 feet 기준 (--for US)
When   사용자가 "180cm" 또는 "1.8미터" 입력
Then   ⚠️ 경고: "수신 측 ft 기준 — 180 cm = 5.91 ft"
  And  복사 가능한 이중 표기 출력: "180 cm (5.91 ft)"
  And  ritual 3단계 → 1단계로 축소
```

### 9.2 [P1] 보고서 / 발표

```
Given  미·영 청중이 있는 발표 (--for US)
When   "10 meter" 입력
Then   feet 값이 함께 출력되어 슬라이드·스크립트에 바로 사용 가능
```

### 9.3 [P1] 영화 / 소비

```
Given  영화에서 "12 feet" 표기
When   "12feet" 입력
Then   ≈ 3.66 m 강조 출력 (1방향, 빠른 감각)
```

---

## 10. CLI 인터페이스 (초안)

```bash
# 기본: meter + feet 이중 출력
python UnitConverter.py "180cm"

# Job A: 수신 측 단위 경고
python UnitConverter.py "1.8m" --for US

# Job B: 청audience preset
python UnitConverter.py "10meter" --for UK

# 전 단위 (기존 FR-02)
python UnitConverter.py "meter:2.5" --all

# 출력 포맷
python UnitConverter.py "meter:2.5" --format json
```

---

## 11. 아키텍처 개요

```
┌─────────┐    ┌──────────┐    ┌───────────┐    ┌─────────┐
│ Parser  │───▶│ Registry │───▶│ Converter │───▶│ Printer │
└─────────┘    └──────────┘    └───────────┘    └─────────┘
     │              ▲                                  │
     │         units.json                              │
     │         dynamic register                        ▼
     │                                    format / dual / warn
     └──────────────────────────────────▶ Validator (FR-03~05)
```

| 컴ponent | 책임 | SRP |
|----------|------|-----|
| **Parser** | 입력 문자열 → (value, unit) | FR-01 |
| **Registry** | 단위·비율 관리, OCP | NFR-01, EXT-01~02 |
| **Converter** | 기준 단위(meter) 경유 변환 | FR-02, FR-09 |
| **Printer** | 출력 포맷, 경고, 이중 표기 | FR-06~08, EXT-03 |
| **Validator** | 음수·형식·미등록 단위 | FR-03~05 |

---

## 12. 성공 지표

| 지표 | 목표 | 측정 |
|------|------|------|
| Job A ritual 단축 | 3단계 → 1단계 | 사용자 시나리오 E2E |
| 파싱 커버리지 | FR-01 + a~c 전체 통과 | TC 100% |
| 경고 정확도 | `--for US` + m 입력 시 100% 경고 | TC |
| 구글 대비 | 동일 Job A를 CLI 1회로 완료 | 수동 비교 |

---

## 13. Mom Test → PRD 매핑 (갭 분석)

| Mom Test Pain | 기존 PRD | 본 PRD 변경 |
|---------------|----------|-------------|
| 가구 오배송 (P0) | ❌ 없음 | **FR-06, FR-07** 신규 |
| 보고서 Q&A (P1) | FR-02 전 단위 | **FR-08** 청audience preset |
| 영화 몰입 (P1) | FR-02 전 단위 | **FR-09** 1방향 강조 |
| 10분 + 구글 (P2→P0) | FR-01 `meter:2.5`만 | **FR-01a~c** 한글·축약 |
| OCP/SRP | NFR-01~02 | 유지 (과제·품질) |
| units.json, format | EXT-01~03 | 유지, **P2 하향** |

---

## 14. 구현 로드맵 (권장)

| Phase | 범위 | FR/NFR |
|-------|------|--------|
| **Phase 1** | 파싱 + 검증 + 기본 이중 출력 | FR-01, FR-02, FR-03~05, NFR-02 |
| **Phase 2** | Job A — 경고·이중 표기 | FR-06, FR-07 |
| **Phase 3** | OCP + units.json | NFR-01, EXT-01~02 |
| **Phase 4** | Job B·C + 확장 | FR-08~09, FR-02-ext, EXT-03 |

---

## 15. 참고

- Mom Test 인터뷰: 2026-06-05 (본 문서 §2)
- 기존 README 요구사항: `README.md`
- 현재 프로토타입: `UnitConverter.py` (`meter:2.5` 형식, 3단위 하드코딩)
