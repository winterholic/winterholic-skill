# 알림: 공급자 수락과 사용자 도달을 분리한다

Firebase Understanding message delivery S08(61–64행)는 sends, Android received, impressions, opens의 범위가 다르고 플랫폼/SDK 조건이 존재함을 설명한다. accepted count로 실제 알림 수신·읽기·행동을 확정하지 않는다.

## 제품 계약
사용자에게 전달할 업무 정보의 목적, 긴급도, 채널, 수신 선택권, quiet hours, 보존 및 유효 기간을 정의한다. 필수 거래/안전 정보와 선택형 마케팅을 동일 기준으로 보내지 않는다. 구체 광고성 정보 의무는 현행 관할 법령 및 공급자 정책에서 별도 확인.
requested→queued→accepted→delivered(지원될 때)→opened의 단계에 fail/unknown/expired가 존재할 수 있다. 예: 공급원 수락 후 최종 상태가 없으면 전달 성공 대신 unknown으로 표시. timeout 후 동일 업무 알림의 멱등 범위·receipt 및 재시도 정책을 선택. 공급자 상태가 늦게 와도 종료된 캠페인·수신 해지·만료 이후 발송 상태를 임의 재활성화하지 않는다.
대량 발송은 명시 승인과 범위·빈도·중단 조건, test sink 및 합성 수신자를 갖춘 격리 환경에서 검증. 오발송 복구는 이미 수신된 메시지 회수와 다른 의미다.
## 실물
operational_contracts.py의 합성 accepted/unknown 상태 모델만 검산. FCM/APNs/SMTP/SMS, 실제 수신/사용자 피로, 법적 적합성 및 대량 발송은 NOT_RUN.

## 근거 범위
2026-12-30 KST. docs/refactoring-plan-v2/evidence/deep-operations-20261230/ 참조. 기존 전체 참고자료 감사와 독립 A/B/C 미완료.
