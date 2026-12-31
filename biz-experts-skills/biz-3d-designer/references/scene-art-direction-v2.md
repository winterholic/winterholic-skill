# 3D 장면: 모델의 합이 아니라 공간의 인상
2026-12-30 · 판단 지식
## 장면 설계
카메라 높이/시야각/거리와 실루엣으로 장면의 읽기 순서를 잡고, 명도 덩어리·광원 방향·환경 반사·접촉 그림자·공기 원근·재질로 깊이를 만든다. 모델·빛·재질·카메라 중 어느 것이 문제인지 하나씩 바꾸고 같은 카메라/노출에서 비교한다. 저폴리·픽셀·셀 셰이딩 등 비사실적 스타일을 PBR 리얼리즘에 맞추려고 하지 않는다.
| 목표 | 조명/재질 접근 | 실패 |
|---|---|---|
| 제품 정확성 | 중립 기준광, 색관리, 검증된 스케일·반사 | 과도한 톤매핑으로 색 왜곡 |
| 감성 환경 | 명도군, 시간대/색온도, 시선 유도와 변주 | 균일한 조명·반복 오브젝트 |
| 스타일화 게임 | 제한된 재질 언어, 그림자 형태, 실루엣 | 사실적 질감만 추가하여 스타일 충돌 |
## Khronos 실제 자료 R-3D01
https://www.khronos.org/gltf/pbr/ (2026-12-30 본문 열람): Sample Assets/Viewer/Validator와 재질별 설명, AO·normal·base color·transmission/volume 등 비교 모델을 제공. 해석: 모서리 윤곽이나 실제 돌출이 중요하면 geometry, 미세 표면이면 normal/roughness를 검토. 투과와 부피 확장은 소비 엔진 지원을 확인한다. Validator는 명세 정합만 확인하며 미적 품질이나 GPU 비용을 보장하지 않는다. 실제 모델 다운로드·렌더 미실행.
Blender Studio lighting breakdown https://studio.blender.org/blog/Sprite-Fright-Master-Class-Lighting-Rendering/ (검색 발췌 확인; 본문 접근 실패): 포즈/레이아웃과 표면·라이팅을 함께 탐색한다는 제작 설명. 인물 얼굴의 국소 대비가 초점이라는 사례는 제품/환경에서 목적별 초점으로 변주한다.
## 합성 장면 테스트
가상의 설원 광장: 카메라/모델 동일 A=균일 ambient, B=방향성 주광·환경광·접촉 그림자와 절제된 지역 색조. 지면과 물체 접촉, 깊이, 원거리 랜드마크, 재질 읽기, 야간 시야를 비교. 별도 비용 variant는 shadow resolution/cascade, LOD/instance, texture size/compression, draw call 수 등을 장치와 엔진의 실제 측정으로 선택. 비가시 영역/실루엣·투명 표면의 오류도 확인. 광원·그림자를 없애고 FPS가 올라간 것만으로 개선이라 하지 않는다.
## 인계
단위·pivot·좌표·카메라·색공간/톤매핑·재질 채널·지원 확장·LOD·collision 별도 자산·권리·대상 하드웨어를 명세한다. 동일 장면의 frame time, 메모리, 텍스처/셰이더 비용과 실제 화면을 같이 비교하며 실기기/렌더 없으면 미검증.

## v3 연계
`lighting-material-camera-contract.md` — 장면·카메라·빛/재질·색관리/채널. [공통 실물](../../../docs/refactoring-plan-v3/pilots/lantern-discovery/README.md)의 flat/directional 실제 analytic render는 물리적 BRDF나 엔진 검증 아님.
