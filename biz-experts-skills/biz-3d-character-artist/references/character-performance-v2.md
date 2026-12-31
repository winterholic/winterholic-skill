# 캐릭터: 조형과 연기의 계약
2026-12-30 · 판단 지식
## 형태에서 행동으로
캐릭터의 역할, 세계의 물리 규칙, 감정 범위, 카메라 거리, 행동을 먼저 정한다. 실루엣(큰 형태)→중간 형태→세부를 설계하며 캐릭터 간 체형·자세·움직임을 구별한다. 사실적 사람과 스타일화 동물은 해부·비례·재질의 기준이 다르다. 사실성을 높인다고 항상 매력이 증가하지 않는다.
## 제작자의 사례 R-CHAR01
Blender Studio Sprite Fright의 Sculpting Advice https://studio.blender.org/blog/sprite-fright-sculpting-advice-for-production/ 와 Illusion of Simplicity https://studio.blender.org/blog/sprite-fright-the-illusion-of-simplicity/ (2026-12-30 검색 발췌 확인, 후자 본문 접근 실패; 직접 실물 검증 없음). 제작 과정에서 캐릭터들을 나란히 비교하고, 셰이딩/리깅/애니메이션을 조기에 탐색하며 큰 형태와 세부의 균형을 고려했다는 설명. 이는 특정 모델을 복제하라는 것이 아니라 개별 정지 이미지의 완성도와 집합 내 조형 관계, 연기 가능성을 함께 평가하라는 근거다.
## 모델/리그 선택
quad 기반 편집·변형 토폴로지는 유용하지만 최종 렌더 메시의 삼각화, 관절 바깥의 삼각형, voxel/rigid 캐릭터에는 다른 전략이 적절할 수 있다. high-poly→retopo→bake도 모든 스타일의 필수 단계는 아니다. 간단한 low-poly 캐릭터는 직접 제작이 더 적절할 수 있다. 실루엣은 geometry, 미세한 표면 변화는 material/normal로 분담한다. 얼굴·관절·꼬리·귀 등 주요 변형부의 edge flow와 weight를 실제 pose에서 확인한다.
## 합성 평가 장면
가상 겨울 동물 3종: 느린 길잡이, 빠른 탐험 동물, 경계하다 인사하는 동물. 실루엣, 귀/꼬리와 보폭, 정지 자세, gaze, 이동 및 상호작용의 예측 가능한 변화로 성격을 구분한다. idle→walk→turn→greet→idle 전환에서 발 미끄러짐, ground contact, joint collapse, root motion, 눈/입 충돌, 카메라 거리별 실루엣, 동일 지형에서 속도 차를 확인. 귀여움 점수 하나로 통과하지 않는다.
## 전달물과 검증
turnaround/표정/극한 pose, 리그·bone naming·bind pose·skin weight, 애니메이션 clip/loop·root motion 기준, 메시/텍스처·재질·LOD/예산, 엔진 import와 권리. 폴리수는 장치/동시 표시 수/셰이더/메모리와 함께 평가한다. 모델이 실제로 움직이지 않으면 변형/연기 품질 NOT_RUN. 기술 검증과 art critique를 분리한다.

## v3 연계
`deformation-performance-and-budget.md` — 변형 모델, 연기의 관찰 단위, 예산·LOD·전달 계약. [공통 실물](../../../docs/refactoring-plan-v3/pilots/lantern-discovery/README.md)는 rigid 구체 조합이며 skin/foot lock/표정 검증이 아니다.
