# supabase-postgres-best-practices — 적용 조건과 실패 사례

2026-12-30. 로컬 companion. 기준 SKILL.md Git blob `d9ef1949f807d0b41ca85d9a0837ad78bf1c58de`. 원본/라이선스/발동 및 실행 경계 유지. 설치 연결과 외부 provenance는 미검증.

### 병목을 실제 쿼리로 식별
설치 Postgres 버전과 실제 쿼리·파라미터·row count·분포·통계·잠금·연결 풀을 고정. EXPLAIN의 planner cost는 벽시계 ms가 아니며 추정 행 수와 실제 실행을 비교. 선택도가 낮거나 작은 테이블에서는 sequential scan이 합리적일 수 있다. 인덱스를 추가하면 쓰기·저장 비용이 늘 수 있으므로 대표 읽기와 쓰기, p50/p95, 결과 동일성을 확인. EXPLAIN ANALYZE는 실제 실행을 수반하므로 승인된 격리 데이터와 읽기 작업 등 안전한 범위에서 검증한다.
### 권한과 정확성
RLS/기본 권한/애플리케이션의 사용자 경계를 분리한다. 접근 제어를 끄는 것을 성능 개선으로 처리하지 않는다. 합성 주문 행에서 사용자 A는 자신의 행만 조회할 수 있고 사용자 B는 다른 행을 조회한다는 기대 결과를 고정하고 실제 승인 환경에서 해당 역할별 결과를 검증. 모의 필터는 실제 SQL 정책의 안전성을 증명하지 않는다.
### 수락
동일 데이터 분포·버전·환경에서 실행 계획, 결과 행과 합계, 쓰기/잠금, 사용자별 접근 계약, migration과 복구를 검증. current 문서 버전이 설치 버전과 다를 수 있음. 실제 DB 접근·SQL 실행·권한 변경 및 프로파일링 미실시.

## 근거와 한계
- https://www.postgresql.org/docs/current/using-explain.htm — Plan estimates, scans and node tree. SEARCH_EXCERPT_ONLY (2026-12-30).
- https://www.postgresql.org/docs/current/ddl-rowsecurity.html — RLS and privileges, policy conditions. SEARCH_EXCERPT_ONLY (2026-12-30).
위 발췌는 해당 조건에만 관련되며 전문 열람 또는 실제 SDK·앱 실행의 증거가 아니다. [합성 계약](../../../docs/refactoring-plan-v2/staging/examples/imported-contract-lab/contracts.cjs), [검증 과제](../../../docs/refactoring-plan-v2/staging/examples/imported-contract-lab/README.md).
