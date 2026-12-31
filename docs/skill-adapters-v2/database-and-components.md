# 조립형 UI와 데이터베이스 외부 지침
2026-12-31 · 공식 공개 검색 자료 확인, 실제 설치된 version 및 권한은 별도 확인.

## shadcn
컴포넌트는 앱이 소유하는 코드이므로 선택/설치가 곧 디자인 완성은 아님. 기존 components.json, primitive base, 스타일·토큰, 아이콘·Tailwind/React 버전, 커스텀 수정, registry dependency 및 배포 계약을 조사. 공식 CLI 문서에는 dry-run/overwrite 옵션이 있으며 2026-07 공식 변경 기록은 신규 기본 base 변경을 안내한다. 기존 프로젝트의 base는 별도로 확인하고 사용자 코드/변형을 강제로 덮어쓰지 않는다. 외부 registry의 출처와 포함 코드·권한을 검토, 명시적 설치 범위 내에서 적용.
같은 컴포넌트도 정보 밀도/위계/상호작용·브랜드 목적에 맞게 조합. 선택 가능한 primitive와 스타일을 무작정 혼합하지 않고 포커스·키보드·스크린리더 이름·dialog 복귀·error/loading 등 상태 및 좁은 화면을 실제 확인. biz-design-system/dev-react가 판단을 보강.
[CLI](https://ui.shadcn.com/docs/cli), [Base UI change](https://ui.shadcn.com/docs/changelog/2026-07-base-ui-default), [Registry](https://ui.shadcn.com/docs/registry/getting-started).

## supabase-postgres-best-practices
dev-postgres는 실제 데이터 계약·격리/내구성·운영 비용을 주도하고, Supabase 규칙은 해당 프로젝트의 운영 환경·버전/확장·pooler·RLS 등 조건에 맞는 후보로 선택. 쿼리의 grain과 정답을 먼저 고정하고 데이터 분포/통계·실행계획·시간/IO·인덱스 유지 비용을 측정. 작은 테이블에서 sequential scan은 합리적일 수 있다. 인덱스를 기계적으로 추가하지 않는다.
RLS 정책·역할 및 권한 검토는 승인된 자체 DB의 합성 데이터에서 정상/거부 결과와 업무 불변식으로 확인. 테이블 권한과 row policy는 별도이며 실제 서비스 보호를 약화시키지 않는다. EXPLAIN과 실행이 동반되는 옵션은 차이가 있으므로 실제 DB 변경/비용 영향을 고려. 운영 대상에 실험 쿼리를 무단 실행하지 않는다.
[EXPLAIN](https://www.postgresql.org/docs/current/using-explain.html), [Row security](https://www.postgresql.org/docs/current/ddl-rowsecurity.html). 실제 Supabase/Postgres 서버 성능/권한 테스트 미실행.
