# DNS와 메일 인증: 관측 위치에 따라 답이 다르다
2026-12-31 · 전문 판단
RFC [9520](https://www.rfc-editor.org/rfc/rfc9520.html) DNS negative caching, [9989](https://www.rfc-editor.org/rfc/rfc9989.html) DMARC 및 [9990](https://www.rfc-editor.org/rfc/rfc9990.html) aggregate reporting 검색 발췌 확인. 기존 RFC 7489 계열만 최신 표준으로 가정하지 않는다.
## DNS
authoritative와 recursive resolver 응답, zone/delegation, record TTL·negative cache와 DNSSEC 검증 실패를 구분. TTL 감소는 이전 TTL로 캐시된 답을 즉시 무효화하지 않는다. NXDOMAIN과 NODATA, 일시 해석 실패의 의미/캐시 정책 차이. 변경 전 현재 zone/위임/TTL, 변경 후 권위 응답과 여러 재귀 resolver의 관측, 이전 서비스 유지 기간. 도메인/인증서 만료와 DNS 장애는 별도.
## 메일 인증
SPF 인증 도메인과 DKIM 서명 도메인, 화면의 Author/From 도메인 구분. DMARC pass는 적어도 한 인증 결과와 해당 도메인의 alignment가 필요. 인증 통과는 발신 내용의 진실성이나 inbox 도착을 보장하지 않는다. forwarder/list와 실제 발송 공급자, 합법 발신자의 alignment·report를 확인. 정책 변경은 실제 수신 오류와 대체 경로 관측, 적용 표준/공급자 지침 확인.
## 검증
자체 승인된 zone/합성 응답에서 TTL·negative cache·권위/recursive 차이, 합성 alignment 판정. wave11의 DNS/메일 alignment fixture는 미실행. 실제 DNS/메일 발송·신규 RFC tree walk 전체 구현도 미실행. 운영 도메인 변경 없음.
