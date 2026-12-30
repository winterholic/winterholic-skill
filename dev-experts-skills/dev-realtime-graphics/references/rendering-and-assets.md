# 렌더링의 구조와 자산
좌표계 local→world→view→clip/NDC→screen, 카메라 projection·near/far·aspect, handedness/axis/unit을 명시. depth precision 부족의 z-fighting과 실제 geometry 겹침을 구별한다. alpha blend는 투명도 순서·depth write·정렬에 영향을 받는다. alpha test/opaque가 적절하면 투명 blending 비용과 정렬 문제를 피할 수 있다. geometry normal/tangent·UV·texture sampler/mipmap·material channel을 분리한다.
## 색공간
Three.js Color Management https://threejs.org/manual/pages/color-management.html (2026-12-31 검색 발췌 확인): 조명/셰이더의 linear working color space와 sRGB 출력 구분. 일반적인 baseColor/emissive의 색 데이터는 적절한 색공간 태그, roughness/metallic/normal 같은 수치 데이터에는 색 변환 금지. HDR 환경맵·tone mapping·exposure·output transform을 함께 고정. 엔진 버전 및 자산의 실제 메타데이터에 맞춘다. 두 번 변환하면 화면이 우연히 적당해 보여도 조명 조건 변화에서 색이 깨질 수 있다.
## 빛과 재질
direct/environment·roughness/metalness·normal/ambient occlusion·reflection·shadow bias/resolution·접촉 그림자·fog. 그림자가 끊기면 light frustum, receiver/caster, depth bias, scale을 하나씩 점검. shadow acne를 강한 bias로 가리면 peter-panning 가능. PBR가 stylized scene의 유일한 정답은 아니다. 카메라/조명 의도는 아트 담당과 확인.
## 에셋 계약
glTF/GLB의 scale/axes/pivot·mesh topology·animation/skin·texture channel/압축 확장·LOD 및 라이선스. 실제 loader/브라우저 지원과 validation을 확인. 압축 전송 크기와 GPU 메모리는 다르다. 기본 크기 추정 RGBA8 1024²×4 bytes=4MiB, 전체 mip chain은 약 4/3배(압축·정렬 제외). 자산 문제를 무조건 shader hack으로 가리지 않는다.
