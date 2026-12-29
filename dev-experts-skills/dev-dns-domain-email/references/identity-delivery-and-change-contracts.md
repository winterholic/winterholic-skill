# 이름·발신 신원·전달 계약
DNS 변경은 authoritative record, resolver cache/negative cache, app cache, TTL/전환 시점을 구분. 레코드 이름의 의미, provider별 UI 표기와 실제 zone, DNSSEC 및 위임/도메인 갱신 책임을 확인. 서비스 주소 변경은 기존/새 endpoint와 사용자 흐름을 함께 검사.
## 이메일
발신 인증, alignment, 도메인 평판, 실제 수신함 전달은 서로 다른 결과. SPF/DKIM/DMARC의 목적과 현재 provider 요구를 공식 문서에서 검증하고 자신의 도메인만 관리한다. 발송 공급원 inventory와 정책 변경에 따른 정상 발신 영향, 모니터링·점진 적용·복구. 등록 정보와 개인 이메일 데이터의 권한/보관을 관리한다. 
## 검증
허가된 자체 테스트 도메인/모의 DNS 자료에서 기대/관측 레코드, 전환 기간, 인증 상태, 정상 수신 및 실패 기록. 인증 통과가 inbox 배달을 보장하지 않는다. 타사 도메인/발신자 사칭·인증 우회는 범위 밖.
