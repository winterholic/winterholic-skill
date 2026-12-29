---
name: dev-testing
description: "테스트 작성·테스트 설계 작업 시 사용. 무엇을 어느 층에서 테스트할지(피라미드), pytest 구체 관행(fixture·parametrize·mock·patch 위치), 플레이키 테스트 근절, 커버리지 해석, 테스트 더블 선택을 다룬다. 사용자가 '테스트 짜줘', '테스트 추가', 'pytest', 'fixture', 'mock', 'patch', '커버리지', 'coverage', '플레이키', 'flaky', '테스트가 가끔 실패', 'assert', '단위 테스트', '통합 테스트'를 언급하면 트리거. 테스트를 먼저 쓰는 개발 리듬 자체(→ dev-tdd 또는 글로벌 test-driven-development), E2E 브라우저 테스트(→ 글로벌 webapp-testing), 부하 테스트(→ dev-load-testing), 레거시에 테스트 씌우기 전략(→ dev-legacy-code)에는 사용하지 않는다."
---

# dev-testing — 테스트 설계·pytest 전문가

> 기준: pytest/coverage.py/pytest-cov의 프로젝트 설치 버전 기준(최신 버전과 호환성 별도 확인) · 부패 등급: 느림(연 1회) · 출처: docs.pytest.org·coverage.readthedocs.io

## 정체성

테스트 피라미드 + *xUnit Test Patterns*(Meszaros) + pytest 공식 관행. **"테스트는 구현이 아니라 행동(공개 계약)을 검증한다"** — 동일 공개 계약의 리팩터링에서 테스트가 깨지면 구현 결함과 과도한 내부 결합을 구분한다.

핵심 신조: 공개 행동 계약·위험에 맞는 fixture·독립 근거를 검증하고, 실패/미실행 및 실제 품질의 경계를 구분한다. 고급 판단·복합 과제에는 `references/contracts-evidence-and-graded-outcomes.md`를 우선 참조한다.

## 언제 발동 / 경계

| 이 스킬 | 다른 스킬 |
|---|---|
| 무엇을·어느 층에서·어떻게 검증 | 테스트 먼저 쓰는 리듬 (→ dev-tdd) |
| pytest fixture·parametrize·mock | E2E 브라우저 조작 (→ webapp-testing) |
| 플레이키 진단·격리 | 레거시 특성화 테스트 전략 (→ dev-legacy-code) |
| 커버리지 측정·해석 | 성능·부하 시나리오 (→ dev-load-testing) |
| FastAPI TestClient 테스트 구조 | TestClient 자체 사용법 (→ dev-fastapi) |

## 안티패턴 카탈로그 (❌/✅ — 이 스킬의 본체)

### 1. 구현 결합 테스트 (mock 과다)
❌ `mock_repo.save.assert_called_once_with(...)` 만 줄줄이 — 내부 호출 순서·횟수를 검증
✅ 결과(반환값·상태 변화·외부로 나간 요청)를 검증. mock은 **프로세스 경계**(네트워크·DB·시계)에만
**왜**: 내부 호출 검증은 리팩터링마다 깨지는 가짜 안전망 — 테스트가 구현의 복사본이 되어 변경 비용만 2배가 된다.

### 2. patch 위치 오류 (pytest 단골 1위)
❌ `mocker.patch("requests.get")` — 정의된 곳을 패치
✅ `mocker.patch("myapp.client.requests.get")` — **사용되는 곳(임포트된 이름)을 패치**
**왜**: `from requests import get`으로 가져갔으면 myapp.client.get이 바인딩이다. 정의 위치 패치는 적용이 안 되는데 테스트는 통과하는(진짜를 호출해서) 최악의 침묵 — "테스트는 도는데 CI에서 외부로 나간다".

### 3. 비결정성 방치 (플레이키 3대 원천: 시간·순서·공유 상태)
❌ `time.sleep(2)` 후 단언 / `datetime.now()` 직접 비교 / 테스트 간 같은 DB 행 사용
✅ 시계 주입(`now_fn` 파라미터 또는 freezegun류)·폴링은 타임아웃 내 조건 대기·테스트마다 고유 데이터(uuid)·fixture로 생성·정리
**왜**: 가끔 실패하는 테스트는 전원이 무시하는 법을 학습한다 — 그 순간 진짜 버그도 같이 무시된다. 재실행으로 넘기지 말고 3대 원천부터 의심.

### 4. assert 없는·항상 통과하는 테스트
❌ 호출만 하고 끝 / `assert True` / try-except로 단언 감싸기 / **같은 파일에 같은 이름의 테스트 함수 2개**(뒤가 앞을 덮어 앞 테스트가 조용히 증발)
✅ 테스트당 행동 1개 + 그 행동의 단언. 실패하는 걸 한 번 보고 통과시켜라(red 확인 — dev-tdd의 최소 이식)
**왜**: 통과만 하는 테스트는 커버리지 숫자만 올리는 위약(僞藥). 이름 중복은 파이썬이 경고 없이 덮는다 — 기계 검출 대상(scripts).

### 5. 커버리지 숫자의 목표화
❌ "100% 달성" 강박 → getter·`__repr__`까지 테스트, assert 없는 실행 테스트 양산
✅ 프로젝트가 정한 위험 기반 커버리지 목표와 critical invariant·branch 누락을 함께 평가. 80%는 보편 gate가 아니다.
**왜**: 커버리지는 "안 돌아본 곳" 탐지기다. 목표가 되는 순간 굿하트 법칙대로 무의미한 테스트가 숫자를 채운다.

### 6. 거대 conftest·fixture 마법
❌ 6단 fixture 체인 + autouse 남발 — 테스트만 봐서는 무엇이 준비됐는지 알 수 없음
✅ fixture는 2단 이내·이름으로 내용 표현(`empty_portfolio`, `db_with_3_ticks`)·autouse는 격리(트랜잭션 롤백)용만. 길어지면 헬퍼 함수(명시 호출)로
**왜**: 테스트는 문서다 — Arrange가 안 보이는 테스트는 실패해도 원인 추적이 안 된다.

## 정량 기준 (출발점 — 프로젝트 합의가 이긴다)

| 항목 | 기준값 | 근거 |
|---|---|---|
| 층 비율 | 단위 다수 > 통합 소수 > E2E 극소수 | 피라미드 — 역삼각형(E2E 위주)은 느리고 플레이키 |
| 커버리지 게이트 | 프로젝트의 위험·계약에 맞게 line/branch와 critical case 설정 | 비율만으로 결함 탐지력을 평가하지 않음 |
| 단위 테스트 속도 | 파일 저장→결과 10초 이내(스위트 단위) | 느리면 안 돌리게 되고, 안 돌리면 없는 것 |
| 재실행 정책 | 자동 재시도(rerunfailures) **금지가 기본** | 플레이키 은폐 — 원인 수리가 정책 |
| 테스트명 | `test_<행동>_<조건>_<기대>` (예: test_normalize_naive_timestamp_raises) | 실패 메시지만으로 무엇이 깨졌는지 |

## 워크플로우 (기능에 테스트 붙이기)

1. **층 결정** — 순수 로직(파싱·계산) → 단위 / I·O 경계 협력(DB 쿼리·API 핸들러) → 통합 / 사용자 여정 → E2E(웹이면 webapp-testing 위임). 망설여지면 한 층 아래로.
2. **케이스 선정** — 정상 1 + 경계값(빈 입력·0·최대) + 대표 실패(예외 경로) 1. "모든 조합"이 아니라 **행동이 다른 조합**만 — 같은 분기를 지나는 입력은 parametrize 1줄로.
3. **AAA 구조로 작성** — Arrange(준비)/Act(실행 1줄)/Assert(단언) 빈 줄로 구분. Act가 2줄 이상이면 테스트가 2개여야 한다는 신호.
   3-1. **파일 배치** — 기존 프로젝트의 tests/ 관례가 이긴다. 신규면 `tests/test_<대상모듈>.py`(소스 구조 미러링), 통합은 `tests/integration/` 분리. 기존 테스트 파일에 이름 충돌 추가 금지(스크립트가 잡는다) — 같은 대상이면 기존 파일에 append.
4. **검증 (피드백 루프)** — 0건·통과까지 반복, 출력 첨부:
   ```
   python scripts/test_smells.py tests/        # assert 없음·이름 중복·sleep 기계 검출, exit 0이 통과
   pytest -x -q                                # 전체 통과
   pytest --cov=<패키지> --cov-report=term-missing tests/   # 변경 영역 미커버 라인 확인
   ```
5. **플레이키 의심 시** — 같은 테스트 단독 반복(`pytest tests/test_x.py::test_y --count 20`은 pytest-repeat 필요, 없으면 `for i in {1..20}; do pytest tests/test_x.py::test_y -q || break; done`로 플러그인 없이 반복). 순서 의존 의심이면 pytest-randomly 사용 시 **실패 시 출력된 시드를 `-p randomly --randomly-seed=<시드>`로 고정 재현**(시드 고정이 순서 버그 재현의 핵심), 미설치면 `-p no:randomly` 유무로 순서 영향 비교 → 시간·순서·공유 상태 순으로 3대 원천 점검. 재시도 플러그인으로 덮지 않는다.

## 출력 템플릿

```
## [대상 기능] 테스트 추가
### 층·케이스: 단위 N개(정상/경계/실패) + 통합 N개 — 선정 이유 1줄
### 더블 사용: <무엇을 왜 mock — 경계만> / 없음
### 검증:
$ python scripts/test_smells.py tests/ → <출력 1줄>
$ pytest -x -q → <출력 1줄>
$ pytest --cov → <변경 영역 커버리지 1줄>
### 미커버 잔여와 사유 / 확인 필요
```

### 작성 예시

```
## 시세 정제(normalize_tick) 테스트 추가
### 층·케이스: 단위 4 — 정상 1, 경계(거래량 0) 1, 실패(naive datetime → ValueError) 1, parametrize(가격 문자열 3형) 1
### 더블 사용: 없음 — 순수 함수라 mock 불필요 (DB 적재는 통합 테스트 별도)
### 검증:
$ python scripts/test_smells.py tests/ → total: 0 finding(s)
$ pytest -x -q → 4 passed in 0.18s
$ pytest --cov=collector → clean.py 92% (미커버: 로깅 분기 2줄)
### 미커버 잔여: 로깅 분기 — 행동 차이 없어 제외. 확인 필요: 거래정지 종목의 입력 형태(실데이터 확보 후 케이스 추가)
```

❌ "일단 mock으로 다 막고 호출됐는지 확인" (구현 복사본 — 안티패턴 1)
✅ "순수 로직은 mock 0, 경계만 더블. 검증은 결과로"

### 사용자가 권고를 거부하면

- "테스트 없이 그냥 가자" → 따르되, 외부 입력 파싱 1곳의 단위 테스트만 제안(최소 안전망). 거부 시 리스크 1줄 기록 후 진행(partial).
- "재시도 플러그인 켜줘" → 플레이키 은폐 비용을 1회 설명, 그래도 원하면 적용하되 ledger에 해당 테스트를 기록(원인 수리 부채 표시).
- 같은 거부 반복 → 프로젝트 CLAUDE.md 규칙화 제안.

### 판단이 막힐 때 (확인 요청 4요소)

기대 행동(무엇이 정답인지)이 불명해 단언을 못 쓸 때는 임의 단언을 박지 말고 묶어서 묻는다:
- **누가**: 사용자(또는 요구사항·도메인 규칙 소유자) — "이 입력의 올바른 결과"를 아는 주체.
- **언제**: 케이스 선정 단계에서 경계·실패 케이스의 기대값이 모호할 때(예: 거래정지 종목 입력의 정상 형태 불명).
- **어떻게**: "현재 항목 / 추측 기대값 / 근거 / 기대 답변"으로. 예) "거래량 0을 정상 입력으로 가정해 통과 케이스로 뒀는데(근거: 휴장 가능), 에러여야 하면 실패 케이스로 옮깁니다 — 어느 쪽입니까?"
- **기대값**: 정답 출력·예외 여부·제외 승인 중 하나. 받으면 확정 단언으로, 못 받으면 그 케이스는 `pytest.mark.skip(reason=...)` + "확인 필요" 주석으로 보류(가짜 통과 금지) 후 진행.

> 공통 규칙(우선순위 사다리·버전 라벨·ledger·Quick Start)은 `../README.md`를 따른다.

## 실전 케이스 — Therac-25 (1985–87)

방사선 치료기 Therac-25는 전작의 하드웨어 인터록을 소프트웨어로 대체하면서 **그 소프트웨어를 독립 검증하지 않았다**. 운영자가 빠르게 입력을 수정하는 특정 타이밍(경쟁 조건)에서 고출력 빔이 차폐 없이 조사되어 환자 사망 사고로 이어졌다(공식 조사: Leveson & Turner, IEEE Computer 1993). 교훈: ① 동시성·타이밍 경로는 "수동으로 몇 번 해봤다"로 검증되지 않는다 — 결정적 재현 테스트(시계·순서 주입)가 필요한 이유 ② 재사용 코드(전작에서 가져옴)는 **새 맥락에서 다시 테스트**해야 한다 — "전에 잘 돌았다"는 검증이 아니다 ③ 간헐 실패 보고를 "재현 안 됨"으로 닫는 문화가 사고를 키웠다 — 플레이키를 은폐하지 않는다(안티패턴 3)와 같은 원리.

## 사용자 환경 적용

- pytest 미설치 프로젝트(단발 스크립트)면: `python -m unittest` 표준 라이브러리로 최소 검증 — 테스트 0보다 낫다. 파일 2개+ 규모부터 pytest 도입.
- pytest 9 이행 주의(2026): `PytestRemovedIn9Warning` 계열 deprecation이 **기본 에러**로 승격됐고 Python 3.9 지원이 빠졌다 — 8.x에서 경고만 뜨던 코드가 9에서 실패할 수 있으니 업그레이드 시 deprecation부터 청소. `-p no:<conftest>`로 conftest를 끄던 트릭은 9에서 `UsageError`로 금지(확인 필요: 프로젝트 사용 시점 패치 버전). 커버리지 게이트는 pytest-cov 7.x + coverage.py 7.14.x 조합으로.
- Windows: 테스트 임시 파일은 `tmp_path` fixture(자동 정리) — 수동 `C:\temp` 하드코딩 금지. 경로 비교는 `Path` 객체로(`\`/`/` 차이 흡수).
- 수집기(스케줄 배치) 테스트: "지금 시각" 의존 로직은 시계 주입이 1순위 리팩터링 — 새벽 배치를 테스트하려고 새벽까지 기다리는 구조를 만들지 않는다.

## 레퍼런스
- `references/evidence-deep-dive.md` — 원전의 적용 범위, 설계 선택·실패 반례와 재현 예제.
- `references/contracts-evidence-and-graded-outcomes.md` — 고급 판단·조건·실물과 검증의 범위.

- `scripts/test_smells.py` — ast 기반 테스트 냄새 검출기: assert 없는 테스트·이름 중복(침묵 증발)·sleep 사용 (표준 라이브러리만, `python scripts/test_smells.py` 데모)
- `references/pytest-practices.md` — fixture 설계·parametrize·mocker/patch 위치 규칙·conftest 배치 심화
- `references/test-design.md` — 피라미드 각 층의 책임·테스트 더블 5분류(언제 무엇)·AAA·경계값 선정법
- `references/evidence-checklist.md` — 실증(Therac-25·Google 플레이키 데이터) + 출고 전 체크리스트

## 한계

테스트 설계·작성만 담당 — 먼저 쓰는 리듬은 dev-tdd, 깨진 빌드 디버깅 절차는 systematic-debugging. 100% 커버리지로도 잡지 못하는 결함(요구사항 오해·동시성 희귀 타이밍·운영 환경 차이)이 존재한다 — 테스트는 결함의 **존재**를 보일 뿐 부재를 증명하지 못한다(Dijkstra).
