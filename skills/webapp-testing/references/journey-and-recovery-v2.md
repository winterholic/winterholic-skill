# 사용자 여정과 복구 테스트
[Playwright best practices](https://playwright.dev/docs/best-practices), [Locators](https://playwright.dev/docs/locators) 공개 발췌 확인. 실제 사용자 행동/role/name와 web-first assertion, 고정 sleep/networkidle을 readiness의 유일 조건으로 삼지 않는다.
대표 과업의 시작 상태·입력·행동·업무 결과 및 상태 보존, loading/empty/error/retry/중복. 모바일·키보드·브라우저/권한·네트워크 조건 선택. 외부 서비스는 자체 test/mock 또는 승인된 sandbox; 실데이터/실결제/외부 변경 금지. 테스트 데이터를 독립적으로 준비하고 정리.
스크린샷은 렌더 증거, assertion은 행동 증거; role locator가 접근성 전체 평가를 대체하지 않는다. 테스트 서버와 실제 배포 환경의 revision/설정 차이. 실제 테스트 환경과 사용한 브라우저/viewport 보고. 원본 LICENSE 보존.

## v3 판단 — 실제 계약과 반례
[Playwright locators](https://playwright.dev/docs/locators), [best practices](https://playwright.dev/docs/best-practices). DOM re-render 시 locator는 새 요소를 찾을 수 있지만 클릭 actionability는 업무 commit 증거가 아니다. 예: 저장 버튼 클릭 후 success toast가 보여도 reload에서 데이터가 사라지면 실패. 사용자 관점 locator와 web-first assertion, 독립 browser context/fixture, loading/error/retry 및 중복 부수효과를 검증한다. 실제 서비스에 결제/전송하지 않고 test server 또는 승인 sandbox만 사용. helper 실행 전에 출처·권한·위험을 확인하고 신뢰 여부가 불명확한 스크립트는 먼저 검토. cross-browser 지원과 접근성은 실행한 엔진·조건만 주장.
