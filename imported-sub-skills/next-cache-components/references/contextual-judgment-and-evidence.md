# 캐시의 정합성과 격리

상태: LOCAL_COMPANION_STAGED / VERIFICATION_PENDING. 기존 배포본을 변경하지 않음; 실제 활성 연결 미실시.
기준 Git blob: 26e5ae3c8884387bc5e4c9410edf332cf84a39c2.

## 판단
프로젝트의 실제 Next 버전과 Cache Components 설정을 확인하고 정적 shell, 공개 공유 데이터, 요청별/사용자별 데이터를 구분한다. 캐시 키·수명·갱신·무효화 범위와 동시 갱신의 영향을 정의한다. 버전에 맞는 공식 API만 선택한다.

## 대조 사례 (합성)
공개 상품 목록은 일부 공유 캐시를 활용할 수 있지만 로그인 사용자의 장바구니는 데이터 격리 없이 공유하지 않는다. 가격 변경 후 즉시 읽기와 배경 갱신의 요구도 구별한다.

## 조건·제약
API 지원·호스팅·캐시 백엔드 조건 현재 확인. 인증·개인화·데이터 일관성 우선. upstream과 wrapper 원문 보존.

## 검증 과제 (미실행)
두 사용자/공개 요청 fixture에서 격리·갱신·stale read·navigation·배포 빌드 검증. upstream blob 비교는 별도.

출처: 기존 SKILL 분석과 독자 합성. upstream 리비전/라이선스 전문 및 최신 API 원전 확인, 실제 런타임, 독립 A/B/C 미실시.
