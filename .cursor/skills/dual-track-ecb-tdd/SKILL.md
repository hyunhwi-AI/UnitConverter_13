---
name: dual-track-ecb-tdd
description: >-
  Runs Dual-Track TDD with ECB layers for Unit Converter (root production code).
  Use for RED, GREEN, REFACTOR, Dual-Track, ECB, UI/Logic tracks, FR-xx, D-xx,
  or tests under tests/customer or tests/developer. For RED-only use Command
  /tdd-red which defers to this skill for GREEN and REFACTOR.
---

# Dual-Track TDD · ECB (Unit Converter)

| 연결 | 파일 |
|------|------|
| **Rule** | `.cursorrules` |
| **Command (RED만)** | `/tdd-red` → `.cursor/commands/tdd-red.md` |
| **Harness** | `docs/HARNESS.md` · `tests/manifest.json` |

> **RED만:** `/tdd-red` Command 우선. **GREEN·REFACTOR·전체 사이클:** 이 Skill.

---

## 용어

| 용어 | 값 | pytest |
|------|-----|--------|
| **TDD Phase** | `red` \| `green` \| `refactor` | — |
| **PRD Phase** | `1` \| `2` \| `3` \| `4` | — |
| **UI Track** | 수용·CLI | `customer` |
| **Logic Track** | ECB 단위 | `developer` |

선언 예:

```
TDD Phase: green | PRD Phase: 1 | Layer: Boundary | Track: Logic (developer) | Test ID: D-B01 — GREEN
```

---

## 언제 이 Skill을 켜는지

| 상황 | Skill | Command `/tdd-red` |
|------|:-----:|:------------------:|
| RED / GREEN / REFACTOR / 전체 사이클 | ✅ | RED만 ✅ |
| `tests/`·루트 `UnitConverter.py` TDD | ✅ | RED 시 테스트만 |
| Ask·리뷰만 | ❌ | ❌ |

---

## UI Track vs Logic Track

| | **UI Track** | **Logic Track** |
|---|--------------|-----------------|
| **역할** | PRD Given/Then·CLI 수용 | ECB 단위 (Entity/Control/Boundary) |
| **pytest** | `customer` | `developer` + `ecb_<layer>` |
| **경로** | `tests/customer/` | `tests/developer/{entity,control,boundary}/` |
| **Test ID** | FR/NFR/EXT (`manifest.json`) | D-* ([reference.md](reference.md)) |
| **Layer 선언** | `N/A` | Entity / Control / Boundary |
| **RED 순서** | 동일 FR에서 **먼저** | UI RED 이후 |

---

## 공통 전제

1. `README.md`, `Report/*.md` — **PRD Phase**·P0.
2. 프로덕션 → **루트만**. `unit_converter/` 구현·수정 금지.
3. 테스트 → `tests/` 만. ECB import: `.cursorrules`.
4. 금지: skip, xfail, assert 완화, RED 없는 GREEN.

---

## RED (7단계)

1. 선언: `TDD Phase: red`, Track, Layer, Test ID.
2. Given/Then: manifest (UI) 또는 D-* (Logic).
3. **UI Track** RED: `tests/customer/`.
4. **Logic Track** RED: `tests/developer/<layer>/`.
5. skip 제거 = Given/Then과 동시.
6. pytest (아래 매트릭스) — **FAIL** 확인.
7. (선택) `/tdd-red` Command와 동일 절차.

---

## GREEN (6단계)

1. 선언: `TDD Phase: green`.
2. **최소 구현 — 루트만** (`UnitConverter.py`, `parser.py` 등). `unit_converter/` 사용 안 함.
3. ECB import 준수.
4. Logic → 단위 PASS; UI → customer PASS.
5. pytest (GREEN 행).
6. skip 0.

---

## REFACTOR (6단계)

1. 선언: `TDD Phase: refactor`.
2. 루트 모듈 SRP·OCP 정리; assert 의미 불변.
3. ECB·import 재확인.
4. 테스트 본문 변경 금지(깨지면 구현 롤백).
5. pytest 회귀.
6. `Report/*.md` 요약 권장.

---

## Test/Review Loop — pytest

| 시점 | 명령 | 기대 |
|------|------|------|
| RED 후 | UI: `pytest tests/customer -k <ID> -v --maxfail=1` | **FAIL** |
| RED 후 | Logic: `pytest -m "ecb_<layer> and developer" --maxfail=1` | **FAIL** |
| GREEN 후 | `pytest -m "customer and p0"` (PRD Phase 1) | PASS, skip 0 |
| REFACTOR 후 | `pytest -m "customer and p0"` + `pytest -m developer` | 회귀 없음 |
| PRD Phase 완료 | `pytest` | 실패 0, skip 0 |

`scripts/run_dual_track.ps1 -Track p0`

---

## 완료 보고

```markdown
## TDD 완료 보고
- TDD Phase: red | green | refactor
- PRD Phase: 1
- Track: UI (customer) | Logic (developer)
- Layer: …
- Test ID: FR-xx / D-xx
### pytest
- 명령 / passed / failed / skipped
### 변경
- 루트: …
- tests: …
```

---

## 추가 자료

- [reference.md](reference.md) — D-*
- `.cursor/commands/tdd-red.md` — RED Command
- `docs/PRD.md` §8
