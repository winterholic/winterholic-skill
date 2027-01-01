# EXPLAIN 읽기·인덱스 유형 선택·keyset 상세 (SKILL.md 비중복)

## EXPLAIN 노드 빠른 해석표

| 노드 | 뜻 | 문제 신호 |
|---|---|---|
| Seq Scan | 전체 읽기 | 대형 테이블 + Filter에서 대부분 제거 → 인덱스 후보 |
| Index Scan | 인덱스로 행 위치 찾아 테이블 접근 | rows 많으면 랜덤 I/O 폭증 — 차라리 Seq가 빠를 수도(플래너가 보통 옳다) |
| Index Only Scan | 테이블 안 감(인덱스만으로 응답) | 인덱스가 필요한 값을 제공하고 visibility map으로 가시성을 판단할 수 있으면 heap 접근 감소. Heap Fetches는 최근 변경/visibility 상태·vacuum·workload에 따라 달라짐 |
| Bitmap Heap Scan | 인덱스로 후보 모아 한 번에 테이블 접근 | 중간 선택도에서 정상 — 이상 아님 |
| Nested Loop | 바깥 행마다 안쪽 반복 | 바깥 rows 추정이 틀려 실제 수만 번 돌면 재앙 — 통계 문제 |
| Hash Join / Merge Join | 대량 조인 표준 | hash/sort의 메모리 예산 및 입력량에 따라 spill 가능; Hash의 Batches >1은 배치 처리 신호 |
| Sort | 정렬 | `Sort Method: external merge Disk` = work_mem 부족 또는 인덱스로 정렬 대체 검토 |

읽는 우선순위(SKILL.md 워크플로우 2의 상세): 추정/actual rows의 큰 차이는 통계·분포·상관·parameter/generic plan 등 원인 후보. ANALYZE는 stale statistics일 때 유효하며 모든 문제를 해결하지 않는다. loops와 상위 노드 누적 비용도 확인.

## 인덱스 유형 선택

| 유형 | 맞는 곳 | 메모 |
|---|---|---|
| B-tree (기본) | =, <, >, BETWEEN, ORDER BY | 일반 equality/range/order 후보. 데이터 분포·쿼리 요구에 따라 선택 |
| 부분 인덱스 | `WHERE deleted_at IS NULL` 같은 고정 조건 | predicate가 실제 쿼리에서 증명 가능하고 대상 subset이 유효할 때 후보. parameterized query 및 generic plan 확인 |
| 표현식 인덱스 | `ON (lower(email))` | 쿼리도 똑같은 표현식이어야 탄다 |
| GIN | JSONB 포함 검색, 배열, pg_trgm(부분 문자열) | 쓰기 비용 큼 — 검색 패턴 확정 후 |
| BRIN | 물리 순서와 상관 높은 컬럼(시계열 append) | 초소형 인덱스 — 거대 시계열 테이블의 base_date에 검토 가치 |
| covering (`INCLUDE`) | Index Only Scan 만들기 | 키엔 안 쓰지만 SELECT에 필요한 컬럼 동봉 |

- CREATE INDEX CONCURRENTLY는 일반 DML을 막는 인덱스 빌드 lock을 피하는 선택이나 여러 scan/transaction 대기·동일 테이블 concurrent build 제한·실패 시 invalid index/쓰기 비용 등이 있다. transaction block 안 실행 불가. 대상/버전·디스크/부하·실패 정리 계획 확인.
- FK 컬럼은 자동 인덱스가 **없다** — JOIN·CASCADE 삭제 느림의 단골 원인. FK 만들면 인덱스 검토가 세트.

## keyset 페이지네이션 구현 상세

```sql
-- 첫 페이지
SELECT code, base_date, close FROM candles
WHERE code = :code
ORDER BY base_date DESC LIMIT 50;

-- 다음 페이지 (커서 = 마지막 행의 base_date)
SELECT code, base_date, close FROM candles
WHERE code = :code AND base_date < :last_date
ORDER BY base_date DESC LIMIT 51;   -- +1행 트릭: 51개 오면 다음 페이지 존재
```

- 정렬 키가 유일하지 않으면 타이브레이커 추가: `ORDER BY base_date DESC, id DESC` + 행 비교 `(base_date, id) < (:d, :id)` — PG의 행 비교 문법이 이걸 한 줄로 만든다.
- 커서 인코딩(API 노출용)은 dev-rest-api-design 소관 — 여기선 키 값 자체가 커서.
- 제약: 임의 페이지 점프 불가(1→7페이지) — 그 요구가 진짜면 OFFSET+상한(예: 최대 100페이지)으로 명시 절충.

## 락·격리 빠른 진단

```sql
-- 지금 누가 누구를 막나
SELECT blocked.pid AS blocked_pid, blocker.pid AS blocking_pid,
       blocked.wait_event_type, blocked.wait_event,
       blocking.state AS blocking_state
FROM pg_stat_activity AS blocked
CROSS JOIN LATERAL unnest(pg_blocking_pids(blocked.pid)) AS blocker(pid)
LEFT JOIN pg_stat_activity AS blocking ON blocking.pid = blocker.pid;
```

- deadlock detected: PG가 한 transaction을 abort하여 해소하는 것 — 로그의 두 쿼리를 보고 **락 획득 순서를 통일**(항상 작은 id 먼저)이 근본 처방.
- 기본 격리 Read Committed에서 "읽고 계산해서 쓰기"는 경합 시 갱신 유실 — `SELECT ... FOR UPDATE` 또는 원자 UPDATE(`SET v = v + 1`)로.

## v3 해석
기존 pg_locks relation-only join은 transactionid/virtualxid·queue ordering 및 실제 충돌 lock mode를 반영하지 못하므로 pg_blocking_pids 기반으로 교정. prepared transaction/parallel worker/관측 권한·스냅샷과 함수 호출 비용의 한계도 고려. 실제 DB에서 진단 쿼리 실행은 미검증.
