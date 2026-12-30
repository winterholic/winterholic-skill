# motion-designer — 표현·제작 판단 심화 (2026-12-30)

핵심 질문: 어떤 속도·간격·위상·멈춤이 의미와 감정을 자연스럽게 전달하는가?

기존 역할·발동 조건·참조를 유지. 해당 판단에 선택적으로 읽는다.

### 타이밍, 스페이싱, 동작의 위계
프레임 사이 이동 간격이 속도이며 간격의 변화가 가속/감속이다. 동일 400ms라도 시작에서 이동량이 집중되면 반응이 빠르고 끝에서 여운을 줄 수 있다. 선형은 일정한 진행 지표나 기계적 이동, ease-out은 직접 조작의 안착, ease-in은 퇴장/출발, ease-in-out은 양쪽 상태의 연결 후보. 무게감은 느린 시간만이 아니라 준비 동작, 관성, 지지/충돌, 후속 움직임을 포함한다.
### 인터랙션과 연출을 분리
UI에서 카드 저장은 눌렀다는 즉시 피드백→실제 저장 중→정본 성공/실패→필요한 후속 안내. 성공 애니메이션을 네트워크 완료 전에 재생하지 않는다. 사용자는 애니메이션 도중 다음 행동을 할 수 있어야 하며 현재 위치에서 역전환한다. 창작 reveal에서는 준비/전개/절정/hold에 시간 예산을 쓰고, 관객의 기대에 따라 느린 컷도 허용. 모든 UI 동작에 장식적 overshoot를 넣지 않는다.
### 제작과 측정
동일 240px 이동에 linear/ease-out/overshoot를 각각 실시간 실행하고 정지·재시작·감소 모션을 비교한다. 60Hz의 프레임 예산은 16.67ms, 120Hz는 8.33ms이지만 전체 프레임 작업에 대한 목표이지 모션 하나에 주어지는 몫이 아니다. transform/opacity 위주로 비교하되 실제 layout/paint/composite 비용과 저사양 기기의 frame pacing을 기록. reduced-motion에서는 비필수 이동을 제거하고 상태 정보 자체는 남긴다. 실제 장치 재생을 보지 않은 경우 자연스러움·프레임 안정성은 미확인.

## 근거·검증 범위
- https://www.w3.org/WAI/WCAG22/Understanding/animation-from-interactions — SC 2.3.3 Level AAA, Intent (lines 21–43). SECTION_READ: 상호작용으로 발생한 비필수 움직임은 비활성화할 수 있게 하며 자동 재생의 2.2.2 기준과 구분한다.
- 원문 전체 정독/실제 창작 효과 재현은 아님. Blender 원문 열람 실패 후 버전별 검색 발췌를 사용; 3D에 한해 명시된 검색 발췌 범위만 확인.
- [실습 안내](../../../docs/refactoring-plan-v2/staging/examples/creative-learning-lab/README.md), [실행 가능한 HTML 비교물](../../../docs/refactoring-plan-v2/staging/examples/creative-learning-lab/comparison.html), [합성 계약](../../../docs/refactoring-plan-v2/staging/examples/creative-learning-lab/contracts.cjs), [Blender 비교 렌더 시작점](../../../docs/refactoring-plan-v2/staging/examples/creative-learning-lab/render_study.py). 실제 브라우저 시각 검토/3D 렌더/실제 사용자 및 독립 A/B/C는 미수행.

## 2차 원전 재검토
2026-12-30 재확인: W3C WCAG 2.2 Understanding SC 2.3.3 (AAA), 본문 21–43 및 83–93. 비필수 상호작용 모션의 비활성화와 자동 애니메이션의 2.2.2 기준을 구분. 모든 전환을 금지하는 규칙이 아니며 필수 모션과 위치·크기·형태를 바꾸지 않는 표현은 구분한다. WCAG 전체 준수나 실물 품질의 증거가 아니다.

## P-C 영상·음향 실물 파일럿 (2026-12-30)
실제 10개 애니메이션 컷에서 작성 필드 확대, 결과물 성장, 배경 변화와 easing을 적용했다. 시작·종료 근처 원본 프레임 차이로 움직임 존재만 확인했다. 변화량 증가가 품질 개선의 증거는 아니다. 실제 전후 상태와 선택의 일치, 타이밍·가독성·불필요한 반복/동작을 평가해야 한다. [실제 실행과 한계](../../../docs/refactoring-plan-v2/evidence/phase3-pilot-c-motion-20261230/audit.md). 독립 A/B/C 및 최종 수락 미실행.

## 4차 고급 지식: 매체 전이와 표현 오류 진단 (2026-12-30)
### 시간함수와 끊김의 정밀 판단
CSS Easing [CD-06]의 해당 초안은 입력 x에서 대응하는 출력 y를 구하는 함수다. 곡선 parameter를 곧바로 시간으로 사용하는 오류를 피한다. 240px 이동에서 시간의 50% 시점 linear 120px, ease-in 약 75.69px, ease-out 164.31px. ease-in-out은 중간 위치가 linear와 같아도 전후 속도가 다르다. 시간 길이, 시작 반응, 경로, frame pacing을 각각 본다.

중간에 방향을 반대로 바꿀 때 실제 표시 위치 164.31px를 새 시작점으로 삼으면 위치 점프를 없앨 수 있다. 속도 연속성은 따로 보장해야 한다. spring의 velocity 보존, 취소와 목표 변경, 실제 상태 전이와 시각 상태를 구분한다. 60/120Hz의 16.67/8.33ms는 전체 프레임 예산이지 모션 duration 권장값이 아니다.

| 목적 | 표현 | 확인 |
|---|---|---|
| 목록에서 상세 | 위치·선택의 연결 | 역전환, 복귀, focus |
| 위험 작업 | 정확한 처리 상태 | 서버 결과 전 성공 표현 금지 |
| 리빌 | 기대와 실제 결과의 대비 | 의미의 이해 |
| 캐릭터 | 무게·성격·동작 의도 | 접촉·anticipation·hold |

모든 요소에 순차 delay를 동일하게 넣지 말고 원인과 반응의 관계를 유지. W3C SC 2.3.3 AAA [CD-07]의 비필수 상호작용 모션 비활성화와 자동 모션의 별도 기준을 확인했다. reduced motion 변형에도 선택·오류·결과 정보와 다음 행동을 유지한다. 무조건 fade만 적용하는 규칙은 아니다. 실제 브라우저/기기·감각 평가는 미실행.

[원전 확인 범위와 수치 예제](../../../docs/refactoring-plan-v2/evidence/phase4-creative-depth-20261230/audit.md). 독립 A/B/C 미실행.
