# 3D 장면의 형태·카메라·빛·재질·전달
2026-12-31 · W2-B. 현실적 제품, 감성 공간, 스타일화 게임은 품질의 목표가 다르다.

## 장면의 시각 관계
camera 위치·높이·방향, focal length/FOV, 대상 거리, framing/출력 비율을 분리. 같은 위치의 FOV 변경은 구도 범위를, 카메라 이동은 물체 사이 원근/시차를 바꾼다. 큰 형태·전/중/후경·명도군, 실루엣·negative space·초점. 과한 blur/bloom/fog는 깊이를 만들면서 제품 형태/랜드마크를 숨길 수도 있다. 광원 각도·크기/거리, 재질·환경 반사·접촉·투과/간접광은 함께 작동. 큰 광원/부드러운 경계와 작은 광원/강한 그림자, 광원의 상대 크기·거리 고려. HDRI·3점 조명은 후보. 제품 정확성은 중립 기준광·실측/색관리, 감성 장면은 명도·색온도/지역 초점, stylized는 형태/그림자 언어. 같은 geometry/camera/exposure에서 flat/directional, material/texture, camera, shadow/IBL/톤매핑을 나누어 비교. 렌더의 차이 존재는 미적/물리적 우위와 다르다.

## glTF와 PBR의 실제 계약
glTF 2.0 metallic-roughness는 전달 모델. roughness는 specular lobe의 거칠기에 관여하며 1이 완전 diffuse라는 뜻 아님. core dielectric F0 약 0.04 모델, 확장 별도. metallic=1에서 base color가 금속 반사에 관여하며 diffuse가 없어진다. 동일 파일도 실제 BRDF/IBL/normal·exposure/tone mapping에 따라 렌더가 다를 수 있음.
- baseColorTexture/emissiveTexture RGB는 sRGB transfer; base alpha는 linear coverage, 저장 texel 비premultiplied. factor는 linear multiplier. 이미지 ICC metadata가 core texture 해석을 결정하지 않는다.
- metallicRoughnessTexture의 G roughness/B metallic, linear; occlusion은 R 채널의 별도 texture 참조. ORM 공유 packing은 가능하나 필수는 아니다. texture fetch/대역폭 및 실제 메모리의 최적화 후보이며 draw call 감소를 보장하지 않음.
- normalTexture tangent-space linear, +X right/+Y up/+Z viewer, scale과 정규화, tangent basis·mesh triangulation 및 UV 방향 일치 확인. normal은 geometry/collision이 아니며 parallax 착시와 실제 displacement/tessellation을 구분.
- alphaMode OPAQUE/MASK/BLEND의 처리 계약, sorting·double-sided normal·cutout 경계/그림자·overdraw·renderer 지원. transmission/volume/clearcoat 등 확장과 fallback 검증.
- 고정 8bit base color 범위는 물리 법칙이 아님. 참조·색공간·재질과 목적에 맞게 검증. texture transfer, scene-linear 연산, 작업 색공간·exposure·tone/gamut mapping, 최종 display encoding 구분.
## 비용/인계
실시간은 목표 장치/해상도/프레임 time·CPU/GPU 병목, draw/pass·materials/shader·overdraw·texture/geometry·메모리. 오프라인도 memory, sampling/denoise flicker·렌더 시간, bit depth/색관리와 재작업. 4K/8K/고폴리가 자동으로 품질을 높이지 않음. 텍셀 밀도는 화면 크기·시각 중요도와 예산. LOD/instancing/mesh compression/texture compression의 지원·실제 비용 및 화면 품질. glTF/GLB scale·axis·pivot·texture URI/extension·validator/actual viewer/target runtime을 분리. DCC master·원본 texture/rights/version, camera/light/color settings, collision 필요 시 별도.
## 실물과 한계
[공통 실물](../../../docs/refactoring-plan-v3/pilots/lantern-discovery/README.md): 자체 NumPy ray-sphere/plane render의 fixed camera/frame 24에서 flat vs directional diffuse+간단 specular/contact approximation. 144 frame 실제 렌더. 320×180 구체 scene이며 물리 glTF BRDF·실제 IBL/GPU/mesh·glTF export/validator·HDR·실기기 비용·미적 우위 미시험. 초기 평균 픽셀 threshold 실패 후 변화 존재 확인으로 좁혔다. 품질 판정 아님.
## 원전
Khronos https://registry.khronos.org/glTF/specs/2.0/glTF-2.0.html material/texture/factor/alpha/normal/skin 관련 본문 직접 접근(2026-12-31). 기존 Disney BRDF 논문/IBL/Blender 제작 작품·실제 sample asset/전체 명세 적합성 미검증.
