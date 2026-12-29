# Cascade와 레이아웃의 실제 선택
## cascade의 원인 분해
origin/importance/layer 순서를 먼저 보고 같은 범위 안 specificity, scope proximity, source order를 본다. specificity만 높이거나 !important를 반복하면 관리 비용이 커진다. normal unlayered rules와 layered rules, important layer 순서의 차이를 확인. [MDN specificity](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Cascade/Specificity). utility/class token과 semantic component의 계약을 선택. Tailwind의 동적 class 탐지 및 @theme 등은 설치 버전의 공식 문서 기준; 임의값은 optical adjustment/외부 규격 등 타당한 예외가 있으며 반복되는 임의값은 토큰 후보.
## 레이아웃의 실패 진단
flex/grid의 intrinsic min-size, min-width:auto, minmax(0,1fr), overflow-wrap, fixed width와 콘텐츠 최소 폭의 상호작용. min-width:0은 줄어들 수 있는 요소의 후보이지 모든 overflow를 숨기는 방법이 아니다. 긴 ID·한국어/영문·숫자·빈 상태·텍스트 확대·키보드/터치. viewport query와 container query는 전체 페이지 vs 재사용 영역의 크기 기준. sticky는 scroll ancestor와 inset, stacking context는 transform/opacity 등 생성 조건, overlay clipping은 overflow와 stacking을 각각 진단. z-index 숫자만 크게 하지 않는다.
## 조립과 실제 결과
업무 표와 감성 소개가 같은 토큰을 쓰더라도 density/layout/표면 역할은 다를 수 있다. 모바일에서 정보 삭제를 최적화로 착각하지 않는다. 기존 화면을 수정할 때 필요한 경계·시각적 위계 보존. [실물](../../../biz-experts-skills/biz-ui-designer/examples/surface-and-density-lab.html). 실제 screenshot 및 computed style·bounding boxes·scrollWidth·focus·reflow 검사. 합성 CSS 테스트는 해당 규칙의 동작 증거이며 미감/모든 브라우저 품질 증거 아님.
