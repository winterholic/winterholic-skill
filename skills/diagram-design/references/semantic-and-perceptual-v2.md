# 다이어그램: 관계가 레이아웃을 결정
기존 geometry/검증 계약 유지. 의사결정자 overview는 시스템 경계·주요 흐름·실패 지점, 개발자 상세는 상태/동기·비동기·권위·예외, 초보 설명은 개념과 예시. 같은 데이터의 추상화 수준을 바꾸되 중요 관계를 없애지 않는다.
시각 변수: 위치·연결·containment·색/형태·선 종류. 방향/의미가 필요한 연결은 legend와 화살표, 중복 색만으로 구분하지 않는다. 삭제가 아니라 의미 보존과 위계가 목표. 복잡한 topology는 그룹·분할 view·필요시 edge label, 억지 축약 대신 상세 첨부. SVG viewBox와 실제 크기·텍스트/선 교차·clip, 대체 텍스트/표. 구조 검사, 실제 렌더, 독자 이해/미감은 별도. 실제 비교 렌더는 별도 검증.

## v3 판단 — 실제 계약과 반례
같은 서비스라도 deployment topology와 request sequence, state transition은 서로 다른 질문에 답한다. 구조도에서 비동기 queue와 동기 호출을 같은 화살표로 그리지 않고 방향·edge label·legend로 의미를 고정. 예: 주문 승인→outbox→worker→PG의 흐름에서 PG timeout 후 unknown/reconcile 상태를 생략하면 잘 정렬된 그림도 오류. 복잡하면 층/하위 diagram을 나누되 경계와 cross-link를 유지. 실제 viewport에서 SVG viewBox, clip, 텍스트/선 교차, 대체 설명을 확인; 색만으로 상태 구분하지 않는다. 실제 독자 이해/미감은 NOT_RUN.
