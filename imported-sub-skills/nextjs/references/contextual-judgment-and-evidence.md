# Next.js 애플리케이션의 실행 모델

상태: LOCAL_COMPANION_STAGED / VERIFICATION_PENDING. 기존 SKILL.md와 upstream 원본 불변. 활성 연결 미실시.
기준 Git blob: 07fae3076ccbd64f443f80ff8c85887abc7523b6.

## 판단
실제 버전·라우터·런타임·배포 대상·서버와 클라이언트의 데이터 흐름을 고정한다. 서버 액션, route handler, RSC, client boundary의 책임을 구분하며 기존 Pages Router와 혼용하는 구성을 고려한다.

## 대조 사례 (합성)
서버에서 읽은 비공개 설정을 client props로 전달하는 문제는 파일 이름이 아니라 데이터 경계로 판정한다. 모든 상호작용이 client root를 요구하지 않는다.

## 조건·제약
버전·호스팅별 공식 지원 확인. 인증·캐시·개인 데이터·hydration·번들 회귀를 별도 검증.

## 검증 과제 (미실행)
최소 App/Pages fixture 및 production build, 탐색, 사용자별 데이터 격리와 에러 복구 검증.

출처: 기존 SKILL 분석 및 독자 합성. 원격 upstream, 라이선스 전문, 최신 공식 문서, 실제 런타임 및 독립 A/B/C 미검증.
