# dev-experts — 맥락별 판단 심화

2026-12-30. 기존 발동·책임·사용자 권한·하네스 규칙을 유지하는 선택 참고 자료.

### 실행 경계와 관측
“React 화면이 느리다”는 스택 정보이지 원인 증거가 아니다. 브라우저 렌더/네트워크/API/DB의 측정 위치를 나누고 최초 확인된 병목과 담당 역할을 연결. 반복 실패면 기존 systematic-debugging 계약을 먼저 적용하고 실제 원인에 해당 전문가를 붙인다.
일반 CRUD 단일 변경은 필요한 언어·프레임워크의 직행 후보. 모바일 기기의 저장 오류에는 native 저장소/동기화/API/권한을 실제 증거로 좁히며 신규 staged 경로를 활성이라고 가정하지 않는다. 스키마와 소비자 계약을 동시에 바꾸는 작업은 파일 소유권이 달라도 인터페이스에 의존하므로 병렬 수정의 순서를 정한다.
검증 표면을 변경과 연결: API 계약, 마이그레이션·롤백, UI 실제 행동, 빌드/패키지, 운영 배포 상태. 기존 프로젝트 규칙과 사용자 WIP를 보존. 실제 전문가 호출 및 runtime 비용을 평가한 것은 아니다.

## 근거 범위
https://www.anthropic.com/research/building-effective-agents — SEARCH_EXCERPT_ONLY: routing과 예측 불가한 하위 업무의 분업. 검색에 실제 반환된 관련 발췌만 참조. 원전 전체 검토 및 효과 실험 아님.
[합성 계약](../../../docs/refactoring-plan-v2/staging/examples/global_contracts_a.cjs), [비교 HTML 원본](../../../docs/refactoring-plan-v2/staging/examples/global-studies/study.html). 실제 모델·브라우저·독립 평가 미실시.
