# TDD RED — 실패 테스트 먼저

Dual-Track TDD **RED(TDD Phase: red)** 만 수행한다. GREEN·REFACTOR·프로덕션 구현은 하지 않는다.

| 연결 | 파일 |
|------|------|
| **Rule** | `.cursorrules` |
| **Skill (전체 TDD·GREEN·REFACTOR)** | `@dual-track-ecb-tdd` → `.cursor/skills/dual-track-ecb-tdd/SKILL.md` |
| **레지스트리** | `tests/manifest.json` (UI), `reference.md` (Logic D-*) |

> RED만 빠르게: **이 Command**. 사이클 전체·pytest 매트릭스·완료 보고: **Skill**을 함께 따른다.

---

## 용어

| | 값 |
|--|-----|
| **TDD Phase** | `red` (이 Command 범위) |
| **PRD Phase** | `1`~`4` — 둘째 줄 `PRD Phase: …` |
| **Track** | `UI (customer)` \| `Logic (developer)` |

---

## 필수 선언

**응답 첫 줄**:

```
TDD Phase: red | Layer: <Entity|Control|Boundary|N/A> | Track: <UI (customer)|Logic (developer)> | Test ID: <FR-xx|D-xx> — RED
```

**둘째 줄**: `PRD Phase: <1~4>`

- UI Track → Layer `N/A`, pytest `customer`
- Logic Track → Entity/Control/Boundary, pytest `developer` + `ecb_<layer>`

---

## 절차

1. `README.md`, `Report/*.md` — PRD Phase·P0 확인.
2. **ID**: UI → `manifest.json` `customer[]`; Logic → `D-*` + `developer` 힌트.
3. **UI Track RED 먼저** (동일 FR): `tests/customer/` — AAA, 마커 `customer` + `p0`/`p1`/`p2`.
4. **Logic Track RED**: `tests/developer/{entity|control|boundary}/` — AAA, `developer` + `ecb_<layer>`.
5. skeleton `skip` 제거 = Given/Then 구현과 동시.
6. **pytest** → 대상 **FAIL** (PASS면 RED 아님).

---

## pytest 예시 (bash)

```bash
pytest tests/customer -k "FR-01" -v --maxfail=1
pytest -m "customer and p0" -v --maxfail=1
pytest -m "ecb_boundary and developer" -k "D-B01" -v --maxfail=1
./scripts/run_dual_track.ps1 -Track p0
```

---

## 보고

```markdown
## RED 보고
- TDD Phase: red | Track: UI (customer) | Test ID: FR-01 — RED
- PRD Phase: 1
- pytest: `...` → N passed, M failed, K skipped
- FAIL: test_… — …
- 변경: tests/... 만
```

---

## 금지

- **프로덕션**: 루트 `UnitConverter.py`·루트 `*.py`, `unit_converter/` **수정 금지**
- Logic Track Domain Mock으로 RED 우회
- assert 완화, skip/xfail, GREEN 선행, golden 갱신(승인 전)

**다음:** GREEN → `@dual-track-ecb-tdd` Skill § GREEN 또는 사용자 요청.
