# browser-extension — 전문 판단 심화 (2026-12-30)

핵심 질문: 종료될 수 있는 worker에서도 사용자 작업을 어떻게 보존할까?

기존 역할/trigger는 유지한다. 기존 도메인 reference와 함께 읽되 해당 의사결정에 필요할 때만 로드한다.

## 저장소 선택과 interruption 모델
Chrome MV3 worker는 평상시 유휴 시 종료될 수 있고 전역 변수가 보존되지 않는다. 정확한 제한과 예외는 대상 Chrome 버전에 따라 다르다. Popup을 닫는 행위와 worker 종료, 브라우저 종료, 확장 삭제를 동일하게 처리하지 말 것.
- 화면 선택·미리보기: UI-local 상태. 브라우저 세션 동안만 유지할 정보: session 저장소 후보(민감 정보 보관의 면허가 아님). 재시작 후 복원할 사용자 설정: local 저장소. 여러 레코드의 원자적 변경: IndexedDB 트랜잭션을 고려. 계정 동기화는 목적·할당량·개인정보 요구를 별도로 평가.
- 저장 후 화면 응답 전에 worker가 종료되어도 재시도 시 같은 사용자 작업이 두 번 반영되지 않아야 한다. 저장에 실패했는데 UI만 성공으로 변경하지 않는다. 권한 철회 시 관련 작업을 중단하고 오래된 상태와 캐시의 삭제/보존 정책을 적용한다.
- 예시: 사용자가 자기 테스트 페이지에 표시 설정을 적용하고 popup을 닫는다. reopening은 실제 저장 revision을 다시 읽어야 한다. 외부 페이지 변경 여부를 저장 성공과 혼동하지 말고 적용 결과가 없는 경우 재적용 선택을 제공한다.
- 실제 검증: unpacked 자체 확장 + 합성 페이지, worker 강제 종료 후 복원, 브라우저 재시작, 권한 거부, 업데이트 전후 migration, offline. 개발자 도구가 열린 상태만의 성공은 부족하다. Safari/Firefox 및 스토어 심사는 독립 평가.

## 근거와 검증 범위
- 원전: https://developer.chrome.com/docs/extensions/develop/concepts/service-workers/lifecycle (Idle and shutdown; Persist data; Choose a minimum Chrome version). 2026-12-30 열람한 관련 부분만 근거로 사용; 전체 원전·모든 버전·기존 역사 사례 재검증 아님.
- 위 예시와 의사결정은 자체 합성 및 설계 제안이며 외부 실측 결과가 아니다. target runtime, 실물 과업, 독립 A/B/C 평가는 미실행.
