# 캐릭터의 개성·포즈·변형
2026-12-29 · topology-rigging의 심화 판단. 타깃 엔진과 렌더 방식, 제작 단계에 따라 토폴로지 조건이 다르다.
## 1. 정지 화면과 움직이는 캐릭터
성격을 색이나 액세서리만으로 표현하지 않는다. 실루엣·큰 덩어리 비례·중심/자세·얼굴 배치·시선·움직임의 리듬을 설계. 인간형과 사족 동물의 골격/관절/보행을 구분하고 stylization은 관찰한 특징을 과장/축약하는 선택. 캐릭터가 작게 보이는 게임에서는 얼굴 디테일보다 귀·몸통·꼬리/자세가 구별에 중요할 수 있다.
## 2. 파이프라인 선택
블록아웃→turnaround/표정·극단 포즈→mesh/rig 및 작은 실제 animation을 일찍 확인. 하이폴/리토폴/베이크는 필요 시 선택; 단순 low-poly 캐릭터는 직접 모델링으로 예산을 만족할 수 있다. 쿼드는 편집/서브디비전과 edge flow에 편리하지만 최종 실시간 렌더는 보통 삼각형으로 처리된다. 삼각형 자체를 금지하는 대신 관절 변형·normal·shading·실제 triangulation을 검증. rigid parts와 deforming mesh를 분리한다.
## 3. 움직임과 연기
걷기/달리기/멈춤/인사/따라오기 동작의 체중 이동·발 접촉·속도/보폭·골반/몸통·시선·꼬리의 후속 움직임. animation speed와 이동 속도가 어긋나면 foot sliding이 생길 수 있다. 상태 간 blend·loop seam·root motion/제어 이동의 계약은 엔지니어와 협업. 정지 pose에서 좋아도 몸이 꺾이거나 지면에 미끄러지면 품질 미달.
[Sprite Fright: Sculpting Advice](https://studio.blender.org/blog/sprite-fright-sculpting-advice-for-production/) 및 [Illusion of Simplicity](https://studio.blender.org/blog/sprite-fright-the-illusion-of-simplicity/): 제작자는 초기 2D/3D 탐색, shading/rigging/animation 탐색 및 캐릭터 사용 상황에 따른 형태를 설명(부분 확인). 이를 early pose/deformation 검증의 참고로 사용.
## 4. 실물 과제
세 동물의 실루엣/turnaround·표정·걷기/인사/멈춤 비교. 동일 조형의 정지 pose와 극단 pose, 발 접촉·관절 변형·카메라별 모습·동시 표시 비용. 과잉 디테일과 단순하지만 개성 있는 캐릭터를 동일 브리프로 비교. 실제 mesh/rig/동작/장치가 없으면 각 품질 항목 미검증.
