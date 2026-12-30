# Wave 4 — 신규 DEV 및 출시 감사 후보
2026-12-31 · 기준 adb111305972c943f3e68d0a1fdf2d7512eede20
- NEW-D01 dev-apple-native: SKILL, 전문 지식 2개, 개발용 평가 명세 1개. IMPLEMENTED_UNVALIDATED.
- NEW-D02 dev-on-device-ai: SKILL, 전문 지식 2개, 개발용 평가 명세 1개. IMPLEMENTED_UNVALIDATED.
- NEW-D03 dev-realtime-graphics: SKILL, 전문 지식 2개, 개발용 평가 명세 1개. IMPLEMENTED_UNVALIDATED.
- NEW-D04 dev-game-engineering: SKILL, 전문 지식 2개, 개발용 평가 명세 1개. IMPLEMENTED_UNVALIDATED.
- NEW-D05 dev-sdk-design: SKILL, 전문 지식 2개, 개발용 평가 명세 1개. IMPLEMENTED_UNVALIDATED.
- NEW-D06 dev-android-native: SKILL, 전문 지식 2개, 개발용 평가 명세 1개. IMPLEMENTED_UNVALIDATED.
- NEW-W01 product-release-audit: SKILL, 전문 지식 2개, 개발용 평가 명세 1개. IMPLEMENTED_UNVALIDATED.
기존 신규 BIZ 5종 포함 12/12 후보 구현. 원래 기준선/267 작업 패킷 유지. DEV/BIZ 활성 라우터와 자동 설치 코드는 변경하지 않음. 루트 README에 후보 설치/자동 발견 제외 지침 명시; 설치 도구 자체의 필터 및 런타임 실제 비활성화 검증은 NOT_RUN.
## 조사
Swift Concurrency/WWDC21 SwiftUI, Apple Core ML 성능 분석, llama.cpp llama-bench, Three.js Color Management/Optimize/Cleanup, Godot physics interpolation(4.5), SemVer, Android saved state/Macrobenchmark, Google SRE Reliable Product Launches, W3C WCAG-EM 공식 자료의 2026-12-31 검색 발췌 확인. 원전 전문·실제 샘플 전체 빌드/권리 감사는 미수행. 참고 지식과 자체 해석을 구분.
## 합성 검증
동일 JS 함수/데이터의 인메모리 실행 정상 20/20, 의도적으로 삽입한 결함 11/11 검출. appleStaleRejected, aiKvBytes, aiQualityGate, graphicsBudget, graphicsLifetime, gameTickInvariant, gameEventDedup, sdkRemoved, sdkBump, androidRestore, release-RA-01, release-RA-03, release-RA-04, release-RA-05, release-RA-06, release-RA-07, release-missing-evidence, release-unsupported-na, release-no-scope, release-missing-conditions. 재현 명령: node docs/refactoring-plan-v2/fixtures/wave4/check.mjs. 저장된 파일 자체의 Node 실행은 미수행; fixture는 단순 계산/상태/정책 계약 검사이며 실제 환경의 성능/품질 평가가 아니다. 출시 판정 함수는 합성 예시용이며 실제 제품 승인 도구가 아니다.
## 미검증 및 다음 단계
Xcode/Android 빌드·실기기/서명, 로컬 모델 실측·발열, GPU 렌더/프로파일, 물리 엔진 플레이, 외부 SDK package 소비자, 실제 RC 감사와 독립 A/B/C/holdout, 설치/발동 모두 NOT_RUN. 신규 후보를 채택 완료로 세지 않는다. 기존 254개 작업은 후속 지식 개정과 실제 검증을 병행하며 기존 기준 12개 개정 수를 유지한다.
