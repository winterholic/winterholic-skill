# 캐릭터의 형태·연기·변형·런타임 계약
2026-12-31 · W2-B. 개별 정지 메시의 아름다움뿐 아니라 세계 속에서 역할과 행동을 지속적으로 보여주는 제작 판단.

## 조형과 연기
큰 질량/비례·실루엣·자세→관절/얼굴/손·귀/꼬리→재질/세부의 계층을 실제 카메라와 행동에 연결. 역할이 다른 캐릭터를 같은 체형/색 변형만으로 만들지 않는다. 시작 자세→anticipation→주 행동→settle, 체중 이동·시선/머리 방향·보폭·타이밍, 상대와의 공간을 함께 설계. 사실적 인체와 양식화/rigid 캐릭터는 서로 다른 조형·변형 계약. 실제 idle/walk/run/turn/stop/greet·잡기/놓기·경사/계단에서 실루엣, 관절, 소품 관통, 시선과 표정, 의도한 타이밍을 관찰. foot contact의 world-space 이동과 root motion/in-place clip의 실제 이동 속도, clip 경계의 pose/velocity/phase 및 지형 IK를 확인. 연기의 감정 품질은 독립 관찰 없이는 확정 불가.

## 메시·리그·변형
subdivision quad flow와 triangulated runtime mesh는 목적이 다르다. topology의 loop 밀도·배치 및 pole 주변 곡률·노멀·최종 삼각화가 실제 pose에서 어떤 결과를 내는지 확인. 루프 수를 늘려도 회전축/weight/변형 모델이 틀리면 부피 손실·늘어남 발생. 카메라 거리와 실루엣 중요도에 따라 예산 배분. rigid/voxel/직접 low-poly에는 별도 방법.
Linear blend skinning은 bind 위치에 joint pose transform과 inverse bind를 적용한 결과를 weight로 합산. 합이 1이어도 서로 다른 회전의 선형 합성은 부피 보존을 보장하지 않는다. 극단 예: 같은 축의 +90°/-90° 회전 결과를 반반 합산하면 축에 수직인 벡터 성분이 상쇄된다. 실제 인체 pose의 측정값 아님. dual quaternion·corrective shape·추가 joint·weight/mesh 조정은 후보이며 bulging/scale 및 DCC/엔진 일치도 검증. Blender Armature Modifier Preserve Volume 관련 검색 발췌는 quaternion 기반 부피 보존 옵션 설명, 본문 접근 실패 및 실제 실행 없음.
glTF 2.0 Skinning: joint, inverse bind, JOINTS_n/WEIGHTS_n의 쌍 및 4개씩의 accessor 세트(추가 세트 가능). 4개는 모든 glTF나 GPU의 고정 상한이 아님. importer 지원·정규화·양자화, 실제 skin·animation·scale/rotation/좌표·bind pose 확인. source DCC에서 결과가 좋아도 소비 엔진에서 검증 필요.
UV seam/normal tangent·최종 triangulation·cage는 실제 scale과 근접 surface·ray 방향에 따라 결정. normal은 표면 응답만 바꾸며 실루엣/collision을 만들지 않는다. 높은 디테일을 위한 geometry/displacement/normal/texture의 경계를 실제 화면에서 비교.

## 비용 및 검증
삼각형×개체 수는 단순 base 제출 추정. vertex 분할(UV seam/normal/tangent), skin update와 joint 수·draw/pass, culling/LOD, shader/alpha/overdraw, texture memory/streaming 및 CPU/GPU 목표 프레임에 따라 다름. XR도 stereo 방식·해상도·visibility·장치에 의존. LOD는 화면 점유율·카메라 속도·정체성과 표정·pop·transition 및 clip/material의 실제 비용을 평가. 높은 삼각형 수도 충분할 수 있고 낮은 수도 비싼 shader로 느릴 수 있다. 
인계: source mesh·skeleton/bind/axes/pivot/units, weight/morph/material, clip·root/foot contact·transition, LOD/texture/rights 및 importer version. 실제 장치의 frame time percentile, 최악 동시 표시·화면 품질, 극단 pose와 연기 비평을 별도 확인. polybudget.py는 경험적 범위/명시 per-mesh 한도/instances 추정을 분리; 성능 합격 기준 아님.
[공통 실물](../../../docs/refactoring-plan-v3/pilots/lantern-discovery/README.md)는 3샷 구체 캐릭터의 위치/발 좌표 변화. 실제 skeleton/skin/IK/foot lock/표정·감정 연기 없음. 정지 frame 비교로 최고 수준 캐릭터라고 주장 금지.
## 원전
Khronos https://registry.khronos.org/glTF/specs/2.0/glTF-2.0.html Skinning/material 관련 본문(2026-12-31); Blender https://docs.blender.org/manual/en/5.1/modeling/modifiers/deform/armature.html 검색 발췌, 본문 BLOCKED. 기존 Mori/Polycount/해부·제작 작품 전체 및 실제 DCC/engine 미검증.
