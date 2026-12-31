# 움직임의 시간·연속성·중단·표현
2026-12-31 · W2-B. 모션은 시간이 있는 조형 언어다. 상태 피드백·공간 연속성·인과·주의·감정/리듬 중 역할을 판단한다.

## 1. 시간과 운동
duration은 위치의 함수가 아니다. 진행률 p(t), 거리·scale·opacity의 mapping, velocity/acceleration, path, 시작/종료 상태가 실제 느낌을 결정. 같은 curve라도 이동 거리에 따라 속도가 다르며 같은 duration도 동일 체감이 아니다. 반복 작업/선택은 즉시 수락과 입력 응답, 드문 성공·세계관 발견은 의미 있는 표현·여운을 고려. linear는 타임라인/기계적 등속·연속 진행에 유효하고 가감속과 anticipation/settle은 공간 정착·체중·방향 전환에 유용. 움직임 전부 제거 또는 모든 물체에 bounce 강제 금지. 반복·parallax/zoom/회전은 실제 편안함과 접근성 확인.
Carbon의 productive/expressive는 목적별 언어. 화면에 계속 보이는 물체, 등장/영구 퇴장, 화면 밖에서 다시 나타날 준비를 하는 패널은 다른 운동 의미. Carbon은 가까이 대기하는 패널에는 영구 exit 대신 standard easing을 권하는 예외를 명시. 이를 모든 브랜드의 고정 curve로 강제하지 않는다. 여러 요소가 동시에 움직여 모든 주의를 요구하는 실패와 관계를 보여주는 그룹 움직임/군집은 다르다. 동일 duration의 stagger 전체 시간=(n−1)×delay+duration. 작업 가능 시점을 마지막 stagger까지 지연하지 않도록 한다.

## 2. 상태와 중단
실제 수락/처리/결과·미확정과 연출 시작/끝은 별개. 요청 직후 성공을 연출하지 않는다. 역방향 조작에서 현재 위치/속도로부터 새 목표 전환 또는 의도적 snap; 오래된 timer/transitionend가 새 목표를 덮지 않도록 revision/target 구분. 취소·reduced-motion 변경·unmount·background tab·복귀에도 의미 상태와 focus/aria/scroll 일치. 기기별 input·latency 및 실제 frame time 검사.
WCAG 2.2 SC 2.2.2(A)의 자동 시작/5초 초과/병행 움직임과 자동 갱신 별도 조건, SC 2.3.3(AAA)의 상호작용 motion 비활성화 및 필수 예외, SC 2.3.1(A)의 3회 초과 flash 또는 threshold 조건 구분. 모션 감소는 기능/정보 제거가 아니다. 큰 이동·시차·회전/반복을 대체하고 상태 텍스트·명료한 focus/input, pause/skip 및 실제 설정 존중. 전역 duration 0.01ms만으로 JS/canvas/video/loop와 상태를 검증하지 못한다.

## 3. 성능과 전달
60Hz interval 약 16.67ms, 120Hz 약 8.33ms. 전체 시간 예산이지 animation만을 위한 시간이 아니다. MDN rendering waterfall의 style/layout/paint/composition 관계 및 적절한 레이어의 transform/opacity 이점. layout이 필요한 애니를 일률 금지하지 말고 transform/FLIP과 실제 비용 비교. transform은 layout box/hit test/clip·텍스트 품질과 다른 결과를 낼 수 있고 GPU 승격은 보장 아님. will-change는 힌트이며 layer/texture memory와 실제 trace 확인. CSS/WAAPI/JS·SVG/Lottie/Rive/영상은 표현·상태·재현/파일/CPU/GPU·지원 runtime에 따라 선택.
검증: 시작/중간/끝의 형태·읽기, 반복·interruption/reversal, pending→failed/unknown→success, reduced-motion 전후, 저사양 frame time·input response 및 focus/semantic state를 실제 관찰. 표현 평가와 기술 검사 분리.
[공통 실물](../../../docs/refactoring-plan-v3/pilots/lantern-discovery/README.md)은 실제 144 frame의 캐릭터 접근·컷이나 rigid 구체·단순 linear 이동 및 foot cycle이다. 전체 시청·UI 중단/reduced-motion/실기기/사용자 편안함 NOT_RUN.
## 원전
Carbon https://www.carbondesignsystem.com/building-blocks/foundations/motion/overview (Style/Easing/exit exception), MDN https://developer.mozilla.org/en-US/docs/Web/Performance/Guides/Animation_performance_and_frame_rate (rendering waterfall/property cost), W3C https://www.w3.org/TR/WCAG22/ 및 https://www.w3.org/WAI/WCAG22/Understanding/animation-from-interactions.html 관련 본문 2026-12-31 직접 확인. 기존 Disney 저서 전체, 플랫폼 토큰 최신 전수 검증/원전 작품 미확인.
