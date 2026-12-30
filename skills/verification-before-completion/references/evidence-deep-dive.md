# verification-before-completion — 맥락별 판단 심화

2026-12-30. 기존 발동·책임·사용자 권한·하네스 규칙을 유지하는 선택 참고 자료.

### 주장-증거 매트릭스
“파일 생성”, “정적 검사 통과”, “회귀 통과”, “배포 반영”, “사용자 여정 정상”은 다른 주장이다. 예: commit SHA A의 단위 테스트 green, SHA B의 운영 배포 성공, 운영 화면未검증. A의 결과로 B의 기능 정상이라고 주장하지 않는다. 사용 환경·빌드/릴리스 digest·명령·출력·실패·대상 범위와 실제 관측 시각을 연결.
검증 강도는 변경 위험에 맞춘다. 문구 변경은 렌더와 의미 보존, API 변경은 행위/오류/호환, 저장·복구는 재시작 및 실패 경로, 배포는 실제 버전/대표 여정/운영 복구. 좁은 검증이 충분한 작은 변경에 무관한 전체 테스트를 강제하지 않는다.
가상 완료 원장: 구현 PASS, 정적 PASS, 실제 운영 NOT_RUN, 필수 운영 확인 PENDING → 구현 완료, 운영 정상 미확인. 사용자의 검증 생략 요청은 증거 부족 표시이지 사실과 다른 합격의 허용이 아니다. 실시간 접근 부재는 blocker를 명시하고 가능한 다른 검증 결과를 제출한다.

## 근거 범위
https://playwright.dev/docs/best-practices — SEARCH_EXCERPT_ONLY: 실제 사용자가 보는 행동을 검증. 검색에 실제 반환된 관련 발췌만 참조. 원전 전체 검토 및 효과 실험 아님.
[합성 계약](../../../docs/refactoring-plan-v2/staging/examples/global_contracts_a.cjs), [비교 HTML 원본](../../../docs/refactoring-plan-v2/staging/examples/global-studies/study.html). 실제 모델·브라우저·독립 평가 미실시.

## 실제 증거 재감사와 범위 (2026-12-30)
기존 산출물의 해시·영상 전체 디코딩·XLSX ZIP/XML을 실제 다시 검사한 P-F 사례. 이전 기록을 읽어 확인한 항목과 실제 이번 재실행을 분리한다. 일치하는 artifact도 기능/미감/학습/배포 전체를 검증하지 않는다. 다른 digest·범위의 영수증과 모순되는 결과를 성공으로 합산하지 않는다. [검증 범위 및 반례](../../../docs/refactoring-plan-v2/evidence/phase3-pilot-f-release-20261230/audit.md). 실제 출시 승인이나 독립 A/B/C 미실행.
