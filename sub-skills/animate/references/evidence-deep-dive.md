# animate — 전문 작업 판단 심화

2026-12-30. 기존 발동·범위·라이선스와 사용자 작업 보존 계약 유지. 로컬 companion이며 원본 SKILL.md를 변경하지 않음. 런타임 연결/출처 provenance 확인 대기.

### 상태 전이가 먼저다
입력→실제 작업 중→성공/실패→다음 행동을 먼저 정의한다. 비동기 저장을 눌렀을 때 즉시 눌림 피드백은 가능하나 완료 효과는 실제 저장 확인 후에만 사용. 목록 재정렬에는 이전 위치와 새 위치의 연속성이 유용할 수 있으나 대량 목록의 매 항목 등장 효과는 사용자가 기다려야 하는 시간을 늘린다.
### 움직임 설계
예: 같은 카드의 선택 변경에 150ms opacity, 이동 관계를 보여 주는 재정렬에 220ms transform, 애니메이션 없는 대안. 수치는 실험 후보이지 필수 규칙이 아니다. 지속시간과 가속뿐 아니라 역전환/취소, 입력 지연, 포커스와 실제 DOM 상태를 확인. reduced-motion에서는 필수 정보와 조작은 남기고 비필수 이동을 없앤다. 60Hz의 전체 프레임 예산은 약 16.7ms로 한 모션에 전부 쓸 수 없다.
### 실제 검사
동일 입력·데이터·기기에서 모션 유무 및 연속 조작을 비교. 자동 반복과 사용자 입력 모션은 적용 기준이 다르다. 아래 HTML은 비교 시작점이며 프레임·기기·시각 승인 미실행. /impeccable 의존이나 원본 동작을 임의로 수정하지 않는다.

## 근거 및 검증 범위
https://www.w3.org/WAI/WCAG22/Understanding/animation-from-interactions — EXCERPT: 상호작용에 의한 비필수 모션을 끌 수 있게 하는 AAA 기준과 자동 재생 기준의 구별. 이번 회차 공개 검색 발췌만 확인. 전문 검토 아님.
[실습 안내](../../../docs/refactoring-plan-v2/staging/examples/sub-skill-studio-lab/README.md), [합성 계약](../../../docs/refactoring-plan-v2/staging/examples/sub-skill-studio-lab/contracts.cjs). 실물 렌더·대상 앱/버전 실행 및 독립 A/B/C는 미검증.
