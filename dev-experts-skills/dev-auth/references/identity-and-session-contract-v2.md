# 인증은 신원을 확인하고 인가는 행동을 결정한다
2026-12-31 · 전문 판단
[NIST SP 800-63B-4](https://csrc.nist.gov/pubs/sp/800/63/B/4/final) 및 [RFC 9700](https://www.rfc-editor.org/rfc/rfc9700.html) 공개 검색 발췌: 인증 보증 수준과 OAuth 보안 권고. NIST 정부 시스템 지침의 적용 범위와 서비스 위험을 구별.
## 모델
사용자/서비스 identity, authenticator, session, delegated authorization 및 resource permission. OAuth는 권한 위임이고 OIDC는 identity 계층; 검증된 공급자 SDK/프레임워크와 공식 최신 계약을 사용. 세션/JWT 선택은 revoke/상태 공유·수명·키 관리·운영 비용. 무조건 짧은 수명보다 위험·재인증·사용성·취소 가능성으로 결정.
## 수명
가입/로그인/재인증/로그아웃/권한 변경/계정 복구의 상태 및 보호 수준. 사용자 복구 과정이 인증 보증을 무효화하지 않도록 설계. 비밀번호는 검증된 password hashing 라이브러리와 현재 정책, password manager·접근성 고려. 서버측 리소스 권한과 세션의 실제 유효성을 구분; 권한 변경의 반영 시점 명시.
## 검증
자체 합성 세션의 만료/취소와 권한 매트릭스. 실제 OAuth/OIDC 공급자·토큰 구현·보안 통합/복구 시험 미실행.
