# 기술 문서는 독자의 현재 과업을 지원한다
Diátaxis [map](https://diataxis.fr/map/), [reference](https://www.diataxis.fr/reference/) 검색 발췌 확인: 학습 tutorial, 작업 how-to, 정보 reference, 이해 explanation의 서로 다른 필요.
## 구조
tutorial은 안전한 완성 경험, how-to는 전제/목표/절차/복구, reference는 제품 실제 계약·타입·기본값·오류, explanation은 이유·tradeoff·대안. 독자가 필요한 곳부터 읽게 연결; 무조건 모든 것을 결론 먼저 쓰는 단일 규칙은 학습 문서에 부적합할 수 있음.
## 예제와 근거
설치 버전·권한·환경·입력/출력·실패 시 확인·정리. 실행하지 않은 예는 명시, 민감 정보/실제 개인 환경 대신 합성 값. 복붙 가능한 최소 예제와 대표 복합 예제, 정확한 옵션/타입 및 최신 근거. 스크린샷과 실제 UI 버전 일치. ADR에는 문제/제약·대안·결정·후속 검토 조건.
## 유지
owner·source of truth·버전/갱신 조건, 문서 코드 snippet 테스트와 broken link 점검. 문서 없음보다 오래된 문서가 나쁜 경우도 있으나 중요한 계약은 없애기보다 상태/검증일/한계 표시. 실제 독자 과업 평가와 전체 문서 link 검사 미실행.

## v3 판단 — 적용 조건과 실패 반례
tutorial은 학습 성공 경험, how-to는 전제·절차·복구, reference는 현재 버전 계약·오류, explanation은 설계 이유와 tradeoff. 위험한 예제는 dry-run/대상 확인·복구 경로 및 실행 권한을 명시. 미실행 예제를 검증됐다고 표기하지 않는다. ADR 결정 변경은 새 기록으로 supersede하고 오탈자/상태 수정은 역사적 의미를 유지하는 범위에서 허용. 문서 수보다 독자의 첫 성공·오해 감소를 평가.
