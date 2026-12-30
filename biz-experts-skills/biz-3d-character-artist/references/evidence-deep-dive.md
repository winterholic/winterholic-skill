# 3d-character-artist — 표현·제작 판단 심화 (2026-12-30)

핵심 질문: 캐릭터의 생동감과 변형 품질을 정지 자세가 아니라 실제 동작에서 어떻게 확보할까?

기존 역할·발동 조건·참조를 유지. 해당 판단에 선택적으로 읽는다.

### 포즈와 성격
컨셉의 표정·동작 키워드에서 silhouette, line of action, 몸통/머리/사지 비례, 지지면과 무게중심을 정한다. 네발동물은 실제 종의 다리 관절·발 접촉·보행 순서를 관찰하고 사람 리그를 그대로 강제하지 않는다. 경계하는 동물은 고개/귀의 주의, 멈춤 뒤의 접근, 거리를 유지하는 동세로 표현할 수 있다. 무작위 흔들림과 과장된 표정만으로 개성을 만들지 않는다.
### 변형 파이프라인
먼저 블록아웃과 주요 관절의 극단 포즈를 검사. 관절 주변의 edge flow와 밀도, 스킨 가중치, 접촉면, rigid 액세서리의 별도 부모를 검토한다. elbow/knee/shoulder/hip/neck에서 volume collapse, candy-wrapper twist, 관절 clipping, UV 늘어짐을 봄. Preserve Volume은 특정 회전 손실에 대한 선택지이며 실루엣·엣지 흐름·가중치/보정 shape를 대신하지 않는다. glTF 등 실제 타깃의 skinning 방식에서 동일 변형을 다시 확인한다.
### 움직임과 엔진 계약
보행 주기당 전진 거리 1.2m, 주기 0.8s라면 기준 속도 1.5m/s. 제어 이동이 2m/s이면 주기당 0.4m 차이가 생기며 foot sliding의 후보 원인. root motion/제어 이동, 발 접촉과 발 IK, blend, 회전·경사·정지 동작을 함께 보아야 한다. 보행 길이·주기 변경은 조형과 무게감에 영향. fixture는 수치와 발 접촉 진단의 원리만 검증한다. 실제 rig, target engine, 걷기·달리기·멈춤·인사·극단 포즈, LOD 및 동시 캐릭터 비용을 독립 비교한다. 하이폴-베이크는 필요할 때만 사용하고 직접 low-poly 모델링도 정당한 선택.

## 근거·검증 범위
- https://docs.blender.org/manual/en/4.5/modeling/modifiers/deform/armature.html — Armature Modifier / Preserve Volume and Vertex Groups. SEARCH_EXCERPT_ONLY: Armature 변형은 정점 그룹 가중치로 뼈의 영향을 조절하고 Preserve Volume은 회전에 따른 부피 손실을 완화하는 선택지다.
- 원문 전체 정독/실제 창작 효과 재현은 아님. Blender 원문 열람 실패 후 버전별 검색 발췌를 사용; 3D에 한해 명시된 검색 발췌 범위만 확인.
- [실습 안내](../../../docs/refactoring-plan-v2/staging/examples/creative-learning-lab/README.md), [실행 가능한 HTML 비교물](../../../docs/refactoring-plan-v2/staging/examples/creative-learning-lab/comparison.html), [합성 계약](../../../docs/refactoring-plan-v2/staging/examples/creative-learning-lab/contracts.cjs), [Blender 비교 렌더 시작점](../../../docs/refactoring-plan-v2/staging/examples/creative-learning-lab/render_study.py). 실제 브라우저 시각 검토/3D 렌더/실제 사용자 및 독립 A/B/C는 미수행.

## 2차 실물/실행 검증 (2026-12-30)
2D 실루엣 렌더는 조형 대조의 일부 증거다. Blender/bpy 부재로 실제 3D 렌더·리깅·관절 deformation·보행과 발 접촉은 검증하지 못했다. 2D 결과를 3D 완성도로 승격하지 않는다. [실행 증거와 제한](../../../docs/refactoring-plan-v2/evidence/phase2-creative-artifacts-20261230/audit.md). 기존 원전 기록은 독립 재확인 정책에 따르며 A/B/C와 최종 승인 대기.

## P-B 탐험 실물 파일럿 (2026-12-30)
플레이어/여우의 작은 형태를 쉼터·호수·능선에서 실제 투영하여 비슷한 색과 크기, 랜드마크에 가려지는 문제를 발견했다. 위치 표식은 보조 단서일 뿐 캐릭터의 실루엣·동작·표정·가독성을 대체하지 않는다. 별도 애니메이션/거리별 실물 및 독립 관찰 필요. [실행 근거와 한계](../../../docs/refactoring-plan-v2/evidence/phase3-pilot-b-exploration-20261230/audit.md). 독립 A/B/C 및 최종 수락은 미실행.

## 4차 고급 지식: 매체 전이와 표현 오류 진단 (2026-12-30)
### 수치가 정상이어도 변형은 실패할 수 있다
glTF 2.0 [CD-05]의 joint/weights와 inverse bind 계약을 확인했다. JOINTS는 해당 skin.joints 목록의 index이며 4개 영향은 attribute set당 제한이다. 추가 set을 타깃 엔진이 지원하는지 확인. normalized unsigned byte/short weight 합은 정규화 전 각각 255/65535여야 한다. .5/.5를 독립 반올림하면 128+128=256. 재정규화 및 joint index 유효성은 실제 import에서 검증한다.

두 joint 변환 후 정점이 +1/-1이면 동일 .5/.5 blend 결과는 0이다. 정규화된 weight와 길이를 보존하는 회전이라도 linear blend에서 볼륨이 붕괴할 수 있다. 극단 twist, shoulder lift/hip flexion에서 joint 중심과 근육 덩어리·edge flow를 관찰한다. topology/가중치·보조 bone·corrective shape·지원되는 다른 skinning 방식은 대안이지 자동 정답이 아니다. rigid 액세서리는 joint attachment와 변형 mesh를 구분한다.

### 접촉과 연기의 진단
보행 주기 1.2m/0.8s의 기준 속도는 1.5m/s, 이동 속도가 2m/s면 주기당 .4m 불일치. 실제 foot sliding은 root motion·blend·IK·경사·회전·접촉 시점과 함께 판단. 발 고정을 위해 몸이 부자연스럽게 늘어나면 다른 문제를 만든다. anticipation/contact/weight transfer/recovery, 캐릭터 성격에 맞는 hold와 반응을 설계하고 정면/측면/극단 자세·이동 중 silhouette·원거리 LOD·실제 엔진 import 후 변형을 대조. 이번에는 이미 변환된 정점의 산술 사례만 실행, 실제 rig와 애니메이션 미검증.

[원전 확인 범위와 수치 예제](../../../docs/refactoring-plan-v2/evidence/phase4-creative-depth-20261230/audit.md). 독립 A/B/C 미실행.
