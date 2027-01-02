# 결제: 돈과 주문의 상태는 별개다
2026-12-31 · 전문 판단
원전 후보 [Stripe PaymentIntents](https://docs.stripe.com/payments/payment-intents), [Webhooks](https://docs.stripe.com/webhooks); 공급자별 전문/계약은 구현 시 확인.
## 상태와 권위
주문 생성/결제 시도/승인/매입/정산/환불/분쟁을 구분. 사용자에게 표시한 가격의 서버측 확정 금액·통화·할인·세금·주문 version과 provider 거래 ID를 연결한다. 정수 최소 화폐 단위는 통화별 소수 자릿수 계약이 전제. 결제 요청 키는 업무 작업 범위와 요청 내용에 묶고 동일 키의 다른 요청은 충돌로 취급. 공급자 timeout 후 결과 미확정이면 새 거래를 만들기보다 지원되는 상태 조회·재조정.
## 이벤트와 원장
결제 완료 화면은 사용자 흐름 신호일 뿐 정산 증거 아님. 공급자가 보증하는 서버 응답·검증된 알림·조회 중 실제 계약에 맞는 근거로 전이. 알림은 중복/역순/지연 가능. 외부 사건 ID와 업무 효과, 주문 권위의 원자적 기록, 누락 시 대사. 예: 10000 승인·4000 부분 환불 → 잔여 6000(수수료/정산 별도). 누적 환불이 확정 금액을 넘지 않는 불변식. 결제 상태와 배송/권한 부여를 분리한다.
## 검증
격리된 자체 fixture의 상태 전이, 재전송, 금액 보존·대사 차이. 실제 PG sandbox·실결제·금융 법규 및 운영 원장 검증은 별도. 테스트에서 실제 금융정보 사용 금지.

## v3 판단 — 적용 조건과 실패 반례
[Stripe idempotency](https://docs.stripe.com/api/idempotent_requests). 결제 멱등 키는 order 전체 하나가 아니라 authorize/capture/refund 등 업무 의도별 구분; 동일 키 다른 payload 거절. 제공자 key retention과 API 버전을 확인(Stripe v1의 저장 응답·만료와 v2 동작이 다름). timeout 후 unknown 상태를 유지하고 동일 키 또는 상태 조회로 대사. 웹훅은 signature 검증·durable 수락·ID 중복 및 순서 역전을 처리. paid/captured/refunded/settled를 별도 의미로 두고 부분 환불 누적액·통화·금액 단위 보존. 실 PG 결제/환불 없음.

## W7 정합성 교정
[Stripe idempotency](https://docs.stripe.com/api/idempotent_requests) 실제 API v1은 endpoint execution 시작 후 첫 결과를 기록(오류 응답 포함), 최소 24시간 이후 키 제거 가능; 제거된 키 재사용은 새 요청이 될 수 있다. v2는 성공한 효과를 반복하지 않고 부분/실패 작업을 지원 범위에서 재시도하는 별도 계약이다. 다른 PG에 그대로 일반화 금지. [Webhook](https://docs.stripe.com/webhooks)은 원시 body 기반 signature 검증 등 공급자 계약 준수. 사용자 대기시간 초과는 금전 상태 실패가 아니다. 동일 환불의 재시도와 같은 금액의 두 독립 부분환불은 작업 identity가 달라야 한다. 개발용 Map fixture는 identity 구분만 검증, PG/원장 실제 내구성 미검증.
