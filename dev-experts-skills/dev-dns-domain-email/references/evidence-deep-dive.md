# DNS와 이메일: 발신 인증 표준과 실제 전달의 구분

RFC 9989 S11(0–12,26–39행)은 2026년 5월 Standards Track DMARC 문서로 RFC 7489 및 9091을 대체한다. RFC Editor의 RFC 7489 상태 S11b(76–80행)는 9989, 9990, 9991을 후속 RFC로 표시한다. 세부 reporting 및 새 discovery 알고리즘은 이번에 읽지 않았으므로 적용 절차를 확정하지 않는다.

## 운영 판단
DNS authoritative record와 resolver/app cache, TTL, 서비스 전환의 사용자 결과를 구분. 소유한 도메인의 정상 변경에서 기존/새 서비스 동작, 발신 공급원 inventory, 실제 provider 정책 및 정당한 발신의 인증 상태를 검증한다. legacy 문서나 DNS UI의 label을 현재 표준의 증거로 쓰지 않는다.
SPF/DKIM/DMARC의 발신 신원 확인 역할과 수신자의 정책 판단, 실제 inbox 전달/평판은 별개다. 인증 상태가 통과하더라도 수신자가 받은 사실이나 열람을 확정하지 않는다. 공급원/도메인 소유권과 변경 승인, 기존 발송에 대한 영향·복구 경로를 기록한다.
## 검증
이번에 실제 DNS 조회·레코드 변경, 발신 인증 검사, SMTP 발송, 도메인 운영 및 최신 공급원 구현 차이 검증은 NOT_RUN. 자체 테스트 도메인과 승인된 수신자만 사용하며 외부 도메인 사칭·인증 우회 및 탐색은 범위 밖. RFC 9990/9991 원문과 현재 provider 지원을 후속 확인한다.

## 근거 범위
2026-12-30 KST. docs/refactoring-plan-v2/evidence/deep-operations-20261230/ 참조. 기존 전체 참고자료 감사와 독립 A/B/C 미완료.
