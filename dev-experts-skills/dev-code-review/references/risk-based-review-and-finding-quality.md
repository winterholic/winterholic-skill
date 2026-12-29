# 위험 기반 리뷰와 발견 품질
[Google 코드 리뷰 기준](https://google.github.io/eng-practices/review/reviewer/standard.html)은 완벽보다 코드 건강 및 필수 아닌 교육적 코멘트의 구분을 강조한다. 빠름은 가치지만 중요한 데이터/권한/사용자 흐름의 검토를 생략할 이유가 아니다.
## 무엇을 먼저 볼 것인가
diff와 요구, 호출자/consumer, 실패·경계·상태, 외부 저장/배포, 기존 테스트가 실제로 검증하는 범위. 변경된 함수만 읽고 상위 계약을 추측하지 않는다. 직접 재현·독립 기대값·실제 artifact를 우선하고 관측 불가 시 가설로 표기.
finding 형식: 위치/버전, 조건, 실제 문제, 사용자/업무 영향, 근거, 최소 수정 후보, 검증. blocker/중요/낮은 위험/nit/question 구분. 여러 증상이 동일 원인이면 중복 수를 세지 않는다. 코드 스타일만 다른 정상 구현을 오류로 분류하지 않는다.
## 검증 과제
합성 SDK default 변경, 올바른 추가 인자, 의도적인 private 이름 변경, stale response의 예제에서 실제 regression과 취향을 구분. 실제 결함의 recall과 false positive, 근거 정확성·수정 비용·미검증, 기존 결과 보존. 코드 리뷰 통과와 전체 제품 release audit는 별도. 요청 범위 밖 실제 수정/승인 금지.
