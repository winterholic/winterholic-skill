# 3d-designer — 표현·제작 판단 심화 (2026-12-30)

핵심 질문: 공간의 깊이·재질의 설득력·의도된 스타일을 독립적으로 진단하는 방법은?

기존 역할·발동 조건·참조를 유지. 해당 판단에 선택적으로 읽는다.

### 씬을 구성하는 다섯 축
카메라: 원근·초점거리·눈높이, 형태: 큰 덩어리와 스케일 기준, 빛: 방향·면적·대비·접촉 그림자, 표면: roughness/normal/metallic/base color, 표현: 색 관리·노출·톤매핑·안개·후처리. 하나의 결함을 다섯 축에서 동시에 수정하지 않는다. 예: 눈 내린 숲이 평면적으로 보이면 먼저 카메라/겹침·지형 높이, 광원 방향/접지, 원경 대기감, 재질 명도·노출을 순서대로 분리해 진단한다.
### 실물 제작의 선택
제품 촬영형: 실루엣을 읽는 카메라, 큰 면광원의 하이라이트, 배경과 재질 대비. 스타일화 월드: 지역마다 형태·소품·광원·색온도의 고유 규칙, 같은 나무의 크기/회전 변주만으로 모든 장소를 채우지 않는다. PBR의 물리적 파라미터는 의도한 표면 반응을 재현하는 수단; toon의 제한된 명암과 그림자는 별도의 표현 문법으로 인정. sRGB base color를 선형 데이터로 잘못 취급하거나 roughness에 sRGB 변환을 적용하면 표면 반응이 달라질 수 있다. 색 관리가 바뀐 두 결과를 조명 개선으로 오인하지 않는다.
### 대조 렌더와 예산
동일 모델·카메라의 A 높은 환경광/약한 방향성, B 방향광+접촉 그림자, C 제한된 색면/비사실적 스타일을 비교한다. Blender 스크립트는 A/B/C 렌더 요청을 재현하는 시작점이며 C는 단순 재질 대비가 아니라 의도된 명암 선택의 실험이다. 제품용의 정확한 색과 영화적 하이라이트 압축은 다른 목적이다. 텍스처 2048² RGBA8 무압축 16MiB, 전체 mip chain 약 21.33MiB; 이는 GPU 실제 압축/메모리 측정이 아니다. 프레임 예산을 맞추려면 시야의 실제 크기, LOD, draw call, 투명 overdraw, 그림자 비용을 프로파일링하되 그림자나 공간 정체성을 무조건 없애지 않는다. 실제 렌더·타깃 기기 검증은 별도.

## 근거·검증 범위
- https://registry.khronos.org/glTF/specs/2.0/glTF-2.0.html — Materials / metallic-roughness material; texture encoding. SEARCH_EXCERPT_ONLY: glTF의 base color RGB는 sRGB로 해석하며 metallic-roughness 텍스처는 선형으로 해석한다.
- 원문 전체 정독/실제 창작 효과 재현은 아님. Blender 원문 열람 실패 후 버전별 검색 발췌를 사용; 3D에 한해 명시된 검색 발췌 범위만 확인.
- [실습 안내](../../../docs/refactoring-plan-v2/staging/examples/creative-learning-lab/README.md), [실행 가능한 HTML 비교물](../../../docs/refactoring-plan-v2/staging/examples/creative-learning-lab/comparison.html), [합성 계약](../../../docs/refactoring-plan-v2/staging/examples/creative-learning-lab/contracts.cjs), [Blender 비교 렌더 시작점](../../../docs/refactoring-plan-v2/staging/examples/creative-learning-lab/render_study.py). 실제 브라우저 시각 검토/3D 렌더/실제 사용자 및 독립 A/B/C는 미수행.

## 2차 실물/실행 검증 (2026-12-30)
기존 조명 3변형 스크립트는 Blender/bpy가 없어 실제 미실행. 환경이 확보되면 동일 카메라와 메시, 실제 Cycles 출력에서 그림자·깊이·재질을 대조하고 GPU/CPU 조건과 비용을 분리 기록한다. [실행 증거와 제한](../../../docs/refactoring-plan-v2/evidence/phase2-creative-artifacts-20261230/audit.md). 기존 원전 기록은 독립 재확인 정책에 따르며 A/B/C와 최종 승인 대기.

## P-B 탐험 실물 파일럿 (2026-12-30)
높이와 지면 좌표를 2D로 투영한 실제 5개 SVG/PNG 시점을 비평했다. 단순 박스/피라미드와 접지 그림자, 객체 중심 정렬은 공간 관계를 검토하는 greybox이며 실제 3D 렌더·재질·광원·occlusion 해결의 증거는 아니다. 가려지는 플레이어와 반복 실루엣을 실제 장면에서 개선할 필요가 있다. [실행 근거와 한계](../../../docs/refactoring-plan-v2/evidence/phase3-pilot-b-exploration-20261230/audit.md). 독립 A/B/C 및 최종 수락은 미실행.

## 4차 고급 지식: 매체 전이와 표현 오류 진단 (2026-12-30)
### 재질과 조명을 분리한 오류 진단
glTF 2.0 [CD-04]에서 baseColor/emissive RGB는 sRGB, metallicRoughness의 G/B와 tangent-space normal은 선형으로 다룬다는 계약을 재확인했다. roughness .5를 잘못 sRGB decode하면 .214가 된다. 실제 반사 폭은 shader·광원과 표면에 의존한다. alpha coverage는 RGB와 구별하고 baseColor 저장 texel은 premultiplied가 아니다. importer의 채널 처리와 렌더 합성은 별도 검증.

| 증상 | 먼저 분리할 변수 | 대조 |
|---|---|---|
| 과도한 번쩍임 | roughness/색공간·광원 면적·노출 | 동일 카메라에서 재질만 변경 |
| 플라스틱 같은 금속 | metallic·roughness·환경 반사 | 중립 광원의 비교구 |
| 공중에 떠 보임 | 접촉 그림자·실제 위치 | 접촉부 확대 |
| 깊이 부족 | 투영·겹침·원경 대비 | 동일 노출, 카메라/거리 대조 |
| 색이 퇴색 | 텍스처 해석·광원 색·tone map | 색 관리와 중립 기준 고정 |

스타일화 표면에 PBR 수치를 기계적으로 현실 재질 이름과 매핑하지 않는다. 실물 색 전달과 영화적 하이라이트 압축은 다른 계약. close-up과 장면 전체를 비교한다.

### 메모리와 장면 품질
2048² RGBA8 base 16,777,216B, 1×1까지 모든 mip payload 22,369,620B. 8×2 비정방형은 8×2+4×1+2×1+1×1=23 texels, 92B. GPU 압축·정렬·residency·복사본·render target은 제외한다. draw call·폴리곤 수만으로 성능을 단정하지 말고 화면 점유율·overdraw·shadow pass·실제 기기 trace를 확인. LOD에서 silhouette, 반사와 animation 변화가 튀는지 검토한다. 실제 glTF import·GPU·3D 렌더 미실행.

[원전 확인 범위와 수치 예제](../../../docs/refactoring-plan-v2/evidence/phase4-creative-depth-20261230/audit.md). 독립 A/B/C 미실행.
