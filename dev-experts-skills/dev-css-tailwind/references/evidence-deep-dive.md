# CSS intrinsic layout과 Tailwind source detection

Tailwind v4.3 공식 Detecting classes(S12, 255–297행)는 소스의 텍스트 token을 탐지하고 JS 문자열 보간의 결과를 해석하지 않는다는 원리를 설명한다. dev와 production이 반드시 다르게 탐지하는 것은 아니다. 완전한 class string의 유한 매핑과 실제 scan 대상, 외부 패키지 경로, CSS custom property를 목적에 맞게 사용. source 경로 차이와 build version을 진단한다.

## 레이아웃의 전문 판단
flex/grid의 intrinsic minimum은 콘텐츠의 최소 크기에 영향을 받는다. 긴 unbreakable ID가 있으면 shrink 가능한 영역도 overflow할 수 있다. min-width:0 또는 minmax(0,1fr)은 track/item이 줄어들 수 있게 하지만 긴 문자열의 실제 wrapping이나 잘림을 별도로 정해야 한다. overflow-wrap:anywhere는 필요한 경우 사용하고, 데이터 표시 의미·복사 가능성을 보존한다. overflow:hidden으로 문제를 숨기거나 모든 text를 강제 truncate하지 않는다.
cascade는 origin/importance/layer와 specificity를 구분한다. overlay는 stacking context와 clipping을 각각 진단하고 sticky는 scroll ancestor 및 inset을 확인. 토큰은 조립의 일관성을 위한 것이며 임의의 optical adjustment와 외부 규격을 일괄 금지하지 않는다. 콘텐츠 밀도·반응형 표현은 화면의 목적에 맞춘다.

## 검증
layout_contracts.py의 Chromium 실제 DOM 측정은 320px flex layout에서 긴 문자열의 overflow와 수정 후 reflow를 비교한다. Tailwind compiler나 실제 디자인 시스템, 다른 브라우저, 사용성/심미 품질은 검증하지 않는다.

## 근거 범위
2026-12-30. 실제 열람 범위 및 실행 여부는 docs/refactoring-plan-v2/evidence/deep-stack-20261230/ 참조. 기존 전체 참고자료·독립 A/B/C 미검증.
