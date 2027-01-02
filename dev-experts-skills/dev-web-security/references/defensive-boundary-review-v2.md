# 웹 보안: 신뢰 경계와 방어 계약
2026-12-31 · 전문 판단
OWASP [Authorization Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html) 공개 검색 발췌: 명시적 기본 거부, 요청마다 권한 확인. 공개 리소스는 명시적으로 허용되는 별도 정책.
## 자산과 경계
서비스의 데이터·업무 효과·사용자 역할·테넌트·외부 의존을 정리. 인증된 주체의 신원과 특정 자원·동작의 권한은 별개. 서버의 권위 데이터와 검증된 정책에 기반하여 권한 판정, 허용되지 않은 경우 업무 효과 없이 종료. UI 표시 여부는 권한 판정 아님. 입력 검증·안전한 출력 렌더링·프레임워크의 검증된 보안 기능, 최소 권한·민감정보 로그 제한을 병행.
## 검토
변경 경계별 요구/통제/실제 테스트와 담당자. 구성/라이브러리 지원 버전 및 공식 보안 권고를 확인하고 보안 패치·백업·감사·복구. 확인되지 않은 결함은 가설로 표기. 실제 외부 대상의 침투·악용 재현 또는 자동 탐색 대신 승인된 자체 앱의 정상/거부 결과와 데이터 불변식을 검증한다.
## 검증
합성 역할/자원 접근 매트릭스와 정상·권한 거부, 변경 없음의 결과. 독립 침투 테스트나 완전한 보안 인증이 아니며 실제 서비스 감사 별도.

## v3 판단 — 적용 조건과 실패 반례
[OWASP CSRF prevention](https://cheatsheetseries.owasp.org/cheatsheets/Cross-Site_Request_Forgery_Prevention_Cheat_Sheet.html). same-site와 same-origin은 다르고 sibling subdomain을 동일 신뢰 경계로 가정하지 않는다. cookie session은 적합한 CSRF token, origin 검증, 안전한 HTTP method와 SameSite를 함께 설계. CORS는 접근 권한 검사의 대체가 아니다. 모든 object/tenant 권한을 실제 저장소 작업 조건에 반영하고 관리자와 일반 사용자, 타 tenant의 합성 fixture를 검증. 출력 인코딩은 HTML/URL/JS 맥락별 다르며 구조 parser·sanitizer의 계약을 검토. 자체 시스템 방어 테스트만 허용; 실제 외부 대상 시험 없음.
