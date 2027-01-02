# 암호화: 목적과 키 수명의 분리
2026-12-31 · 전문 판단
NIST [Authenticator management](https://pages.nist.gov/800-63-4/sp800-63b/authenticators/) 공개 검색 발췌: 인증 키 보호와 인증기 요구사항. 실제 알고리즘/키 길이/규제 프로파일은 최신 권위 자료와 승인된 구현 확인.
## 목적
기밀성, 무결성, 인증, 서명, 비밀번호 검증은 서로 다른 계약. 단순 hash는 비밀 인증이나 암호화가 아님. 비밀번호는 복구 가능한 암호화가 아니라 검증된 전용 password hashing. 애플리케이션에서 프로토콜/프리미티브를 직접 조합하지 말고 검증된 고수준 라이브러리 사용.
## 키 수명
생성/저장/접근/회전/폐기·백업·키 ID와 데이터 버전, 권한 분리. 회전 후 기존 암호문과 신규 데이터의 읽기/쓰기 지원, 복구에 필요한 키의 별도 보호. 알고리즘이나 키가 바뀌어도 데이터의 권위·업무 권한은 별개. 오류를 성공으로 바꾸거나 검증을 끄지 않는다.
## 검증
검증된 라이브러리의 자체 합성 입력으로 정상 복호화·잘못된 데이터 거부·키 버전 처리 및 복원 계획 검토. 실제 KMS/키 회전·프로토콜 구현·독립 암호 감사는 미실행.

## v3 판단 — 적용 조건과 실패 반례
암호화는 confidentiality, 인증 암호는 integrity/authenticity를 함께 다루지만 업무 권한·replay 방지는 별도. AEAD nonce는 같은 키에서 재사용하지 않는 생성/저장 정책이 필요하며 AAD로 버전·tenant·레코드 identity를 묶을 수 있다(기밀화하지 않음). key rotation 시 신규 쓰기와 기존 복호화의 key ID를 구분하고 복구 전 old key 삭제 금지. 비밀번호 해시는 파라미터·버전·재해시 정책을 실제 환경과 라이브러리 기준으로 결정. 실서비스 키/암호문 사용 금지; 합성 로컬 테스트와 운영 보증 구분.

## W7 정합성 교정
[OWASP Password Storage](https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html) Argon2id 또는 scrypt 우선, 기존 bcrypt는 구현의 72-byte 입력 한도 등과 호환 migration 확인. Unicode 25자(가 반복)는 UTF-8 75 bytes라는 실제 Node 테스트. AEAD nonce uniqueness는 동일 키 범위에서 관리하고 AAD로 의도한 context를 인증하되 실제 권한 판단을 대체하지 않는다. 실제 Node WebCrypto AES-GCM roundtrip 및 다른 AAD의 복호화 거부 테스트; nonce collision, KMS, key rotation 및 실제 애플리케이션 검증은 미수행. Fernet은 인증 암호화 포맷이며 arbitrary AAD interface는 별개.
