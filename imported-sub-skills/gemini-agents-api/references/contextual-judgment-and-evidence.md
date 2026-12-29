# 관리형 에이전트 자원과 실행의 분리

상태: LOCAL_COMPANION_STAGED / VERIFICATION_PENDING. 기존 배포본을 변경하지 않음; 실제 활성 연결 미실시.
기준 Git blob: 42a280b48f3d6d3202da5298b1ae2ed690e97643.

## 판단
프로젝트·리전·API enablement·SDK 또는 REST 버전·서비스 계정 권한을 먼저 확인한다. control plane의 자원 생성/변경/삭제와 data plane의 실행을 구분하고 기존 자원 조회와 계획을 선행한다. 자원 lifecycle과 호출 비용을 기록한다.

## 대조 사례 (합성)
새 에이전트 생성과 기존 에이전트 설정 업데이트는 다르며, 동일 display name이 동일 자원 식별자를 뜻하지 않는다. 실행 실패가 리소스 생성 실패를 의미하지도 않는다.

## 조건·제약
현재 지원 API·권한·리전은 공식 문서와 설치 버전 확인 필요. 사용자 권한 범위에서만 변경하고 자격증명 출력·저장 금지. 실제 생성/삭제하지 않음.

## 검증 과제 (미실행)
mock control-plane에서 조회·검증·중복 요청·충돌·권한 거부·partial failure 및 자원 참조 검증.

출처: 기존 SKILL 분석과 독자 합성. upstream 리비전/라이선스 전문 및 최신 API 원전 확인, 실제 런타임, 독립 A/B/C 미실시.
