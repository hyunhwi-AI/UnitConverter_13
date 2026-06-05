# ECB + Dual-Track TDD Harness

> **Status:** 골격만 — 루트 프로덕션·`tests/` 본문 미구현  
> **PRD:** [`PRD.md`](./PRD.md) §8 Test ID, §11 아키텍처

---

## 1. ECB (Entity · Control · Boundary) — 루트 구현

| Layer | 역할 | 루트 모듈 예 (PRD §11) |
|-------|------|------------------------|
| **Entity** | 도메인 값·불변식 | `models.py` 등 |
| **Control** | 유스케이스·오케스트레이션 | `workflows.py` 등 |
| **Boundary** | I/O 어댑터 | `parser.py`, `registry.py`, `converter.py`, `printer.py`, `validator.py` |

**Composition root:** `UnitConverter.py` (CLI 조립)

`unit_converter/` 디렉터리는 **ECB 참조 골격**일 뿐이며, 프로덕션 코드는 **루트에만** 추가한다.

---

## 2. Dual-Track TDD

| Track | pytest | 경로 | Test ID |
|-------|--------|------|---------|
| **UI** | `customer` | `tests/customer/` | FR/NFR/EXT — `manifest.json` `customer[]` |
| **Logic** | `developer` | `tests/developer/{entity,control,boundary}/` | D-* — `reference.md`, manifest `developer` 힌트 |

**권장 순서**

1. UI Track RED → Logic Track RED (동일 FR)
2. GREEN: **루트** 모듈 최소 구현
3. REFACTOR: 루트 모듈 SRP 정리 (테스트 assert 의미 유지)

---

## 3. pytest 마커

| 마커 | 의미 |
|------|------|
| `customer` | UI Track |
| `developer` | Logic Track |
| `ecb_entity` / `ecb_control` / `ecb_boundary` | ECB Layer (Logic만) |
| `p0` / `p1` / `p2` | PRD 우선순위 (UI Track 자동 부착) |

---

## 4. 실행

```bash
pip install pytest
pytest --collect-only
pytest -m "customer and p0"
pytest -m "ecb_boundary and developer"
./scripts/run_dual_track.ps1 -Track p0
```

---

## 5. 파일 맵

| 파일 | 역할 |
|------|------|
| `UnitConverter.py` + 루트 `*.py` | 프로덕션 (GREEN/REFACTOR) |
| `tests/manifest.json` | UI Test ID 레지스트리 |
| `tests/customer/` | UI Track |
| `tests/developer/` | Logic Track |
| `.cursorrules` | Rule |
| `.cursor/skills/dual-track-ecb-tdd/` | Skill (전체 TDD) |
| `.cursor/commands/tdd-red.md` | Command (RED만) |

---

## 6. 다음 작업

- [ ] UI Track: `test_customer_track.py` — 대상 Test ID skip 제거 + Given/Then
- [ ] Logic Track: `tests/developer/**/test_*.py`에 D-* RED 추가
- [ ] 루트 모듈 GREEN ( `unit_converter/` 수정 없음 )
