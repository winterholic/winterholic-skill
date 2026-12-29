# 번들러 선택: 호환성과 측정

상태: LOCAL_COMPANION_STAGED / VERIFICATION_PENDING. 원본 유지. 활성 연결 미실시. 기준 Git blob: 0cad1fdf74f9969f08eaf1202377eb67337acb89.

## 판단
실제 Next.js 버전과 번들러 설정, 개발/빌드 모드, monorepo 경계, 플러그인과 로더, CSS 순서, 서버·브라우저·Edge 대상 및 캐시를 확인한다. 변경 전후 동일 환경에서 cold/warm 시작, HMR, production build 및 기능을 각각 측정한다. 속도 향상 수치를 모든 앱에 일반화하지 않는다.

## 대조 사례 (합성)
단순 앱에서 빠른 HMR이 확인되어도 사용자 정의 Webpack 플러그인이 필요한 앱의 production build 호환성은 별개다. 캐시가 이미 따뜻한 실행과 첫 실행을 비교하면 결론이 왜곡된다.

## 한계
지원 버전·설정·호환성은 현재 공식 문서와 실제 빌드에서 확인. 기존 구성과 사용자 작업을 보존하고 전환 실패 시 안전하게 기존 설정으로 복귀한다.

## 평가 (미실행)
동일 commit·lockfile·기기에서 cold/warm 3회 이상, HMR 및 production build, CSS/asset/route 회귀 및 실패 로그 비교. 원격 upstream·라이선스·최신 원전 및 실제 실행 미검증.
