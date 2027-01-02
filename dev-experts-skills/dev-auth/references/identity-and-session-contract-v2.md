# 인증은 신원을 확인하고 인가는 행동을 결정한다
2026-12-31 · 전문 판단
[NIST SP 800-63B-4](https://csrc.nist.gov/pubs/sp/800/63/B/4/final) 및 [RFC 9700](https://www.rfc-editor.org/rfc/rfc9700.html) 공개 검색 발췌: 인증 보증 수준과 OAuth 보안 권고. NIST 정부 시스템 지침의 적용 범위와 서비스 위험을 구별.
## 모델
사용자/서비스 identity, authenticator, session, delegated authorization 및 resource permission. OAuth는 권한 위임이고 OIDC는 identity 계층; 검증된 공급자 SDK/프레임워크와 공식 최신 계약을 사용. 세션/JWT 선택은 revoke/상태 공유·수명·키 관리·운영 비용. 무조건 짧은 수명보다 위험·재인증·사용성·취소 가능성으로 결정.
## 수명
가입/로그인/재인증/로그아웃/권한 변경/계정 복구의 상태 및 보호 수준. 사용자 복구 과정이 인증 보증을 무효화하지 않도록 설계. 비밀번호는 검증된 password hashing 라이브러리와 현재 정책, password manager·접근성 고려. 서버측 리소스 권한과 세션의 실제 유효성을 구분; 권한 변경의 반영 시점 명시.
## 검증
자체 합성 세션의 만료/취소와 권한 매트릭스. 실제 OAuth/OIDC 공급자·토큰 구현·보안 통합/복구 시험 미실행.

## v3 판단 — 적용 조건과 실패 반례
[RFC 9700](https://www.rfc-editor.org/rfc/rfc9700.html). 인증된 주체와 리소스 접근 권한은 별개. OAuth access token과 OIDC ID token의 목적을 구분하고 issuer/audience/expiry·허용 알고리즘과 redirect/PKCE 계약을 라이브러리로 검증. refresh rotation은 원자적인 소비/발급 상태를 유지하며 정상 동시 호출과 탈취 재사용을 다룬다. 서버 세션도 fixation 방지·logout/revocation·절대/유휴 만료 및 CSRF 정책이 필요. 객체 소유권과 tenant 범위를 모든 권한 경계에서 확인. 실제 IdP 연동과 세션 침투 검증 미수행.

## W7 정합성 교정
[RFC 9700 §4.14.2](https://www.rfc-editor.org/rfc/rfc9700.html#section-4.14.2) public client refresh token은 sender-constrained 또는 rotation으로 replay 탐지 계약을 갖춰야 한다. 실제 IdP의 지원 방식과 family 폐기·동시 refresh·응답 유실 처리·로그아웃과 access token 취소의 범위를 구분한다. JWT는 포맷이지 revocation 정책이 아니다. HttpOnly는 직접 읽기 제한이지 XSS 요청 실행 방어가 아니다. bcrypt byte 제한 및 무음 절단 여부도 구현별 확인.
