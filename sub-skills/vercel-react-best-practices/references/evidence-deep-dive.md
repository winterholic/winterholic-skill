# vercel-react-best-practices — 전문 작업 판단 심화

2026-12-30. 기존 발동·범위·라이선스와 사용자 작업 보존 계약 유지. 로컬 companion이며 원본 SKILL.md를 변경하지 않음. 런타임 연결/출처 provenance 확인 대기.

### 병목의 분해
네트워크·서버·번들 다운로드/파싱·hydration·React 렌더/commit·레이아웃/paint·사용자 입력 지연을 분리한다. Profiler actualDuration은 해당 업데이트의 React 렌더 비용이지 사용자에게 화면이 표시되는 전체 시간이나 네트워크 비용이 아니다. 개발 모드·profiling 빌드·운영 모드의 차이를 기록.
### 대조 가설
독립 작업 120ms와 180ms를 직렬 실행하면 단순 300ms, 완전 병렬이면 이상적으로 max=180ms(자원경합/오버헤드 없음). 후속 데이터가 앞선 권한 판정에 의존하면 단순 병렬화 금지. 모든 컴포넌트에 memo를 추가하면 비교 비용, 메모리, 참조 안정성 등 tradeoff가 생긴다. 실제로 느린 트리와 반복 업데이트를 측정하고 변경 전후 동등한 상태/기능을 비교한다.
### 평가
동일 데이터·환경·네트워크에서 여러 반복의 분포, 번들 결과, 상호작용 성능, 데이터 정합성 및 기능 회귀를 측정. 합성 시간 계산은 실제 성능 벤치마크가 아니며 React/Next 실행 및 공식 원본 변경 없음.

## 근거 및 검증 범위
https://ko.react.dev/reference/react/Profiler — EXCERPT: Profiler의 렌더 시간 측정과 프로파일링 자체 오버헤드. 이번 회차 공개 검색 발췌만 확인. 전문 검토 아님.
[실습 안내](../../../docs/refactoring-plan-v2/staging/examples/sub-skill-studio-lab/README.md), [합성 계약](../../../docs/refactoring-plan-v2/staging/examples/sub-skill-studio-lab/contracts.cjs). 실물 렌더·대상 앱/버전 실행 및 독립 A/B/C는 미검증.
