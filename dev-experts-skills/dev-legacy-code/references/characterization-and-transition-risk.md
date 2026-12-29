# 특성화와 전환 위험
테스트 없는 코드라는 Feathers의 관점은 유용한 위험 신호지만 오래된 의존성·문서/소유자 부재·운영 종료 등 다른 위험도 있다. 특성화 테스트는 실제 동작의 관측값이며 정답의 선언이 아니다. 알려진 버그/정책 위반/의도 불명은 별도 라벨링하고 안전·사용자 영향에 따라 결정.
## seam 선택
순수 함수 추출, 외부 client injection, feature boundary, 입력/출력 contract snapshot, 읽기 전용 비교. mock이 기존 실제 구현을 잘 대변하는지 contract test. 시간·random·locale·순서·환경 차이는 정규화하되 업무 의미가 있는 값을 지우지 않는다.
## 전환
[Fowler Strangler Fig](https://martinfowler.com/bliki/StranglerFigApplication.html)의 점진 교체는 신규와 기존의 공존 비용을 포함한다. 두 writer의 데이터 정합·migration, 접근 권한, 트래픽 전환, rollback 가능한 범위, 기존 제거 조건. shadow 실행은 조회/순수 계산처럼 부수효과 없는 경우부터. 실제 알림/결제/저장을 두 번 실행하지 않는다. 작은 독립 시스템이면 재작성의 비용이 더 낮을 수도 있다.
## 검증
기존/새 구현의 동일 합성 입력·독립 기대값·알려진 결함·의도된 차이. 회귀와 전환/운영 검증을 분리. 기존 private data나 운영 원본을 fixture로 복제하지 않는다. 명확한 제거 조건 없이는 transitional layer가 영구 부채가 될 수 있다.
