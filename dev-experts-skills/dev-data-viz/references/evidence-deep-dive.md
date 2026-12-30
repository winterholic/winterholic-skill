# 데이터 시각화: 읽기 과업과 인코딩의 정확성
Matplotlib ECDF S07 1111–1124행은 경험 누적분포 함수, 입력의 NaN/masked 처리 제약을 설명한다. 분포 비교에서 histogram bin 경계에 민감한 경우 ECDF가 유용할 수 있지만 독자가 확률축을 이해할 수 있어야 한다.
## 과업과 선택
정확한 수치 조회는 표/직접 label, 크기 비교는 공통 기준선의 막대 또는 dot, 시계열은 실제 시간 간격/누락 표시, 분포는 histogram/ECDF/box, 관계는 scatter와 subgroup을 비교. 예: [1,2,2,10]의 median=2, x=2에서 ECDF=0.75. 평균이나 상자 하나가 모든 특성을 나타내지 않는다. 사용자 질문에 따라 평균/표본수/분포를 필요한 정도로 조합한다.
막대 길이의 영점 기준과 위치 기반 dot/line 축의 정당한 확대는 다르다. 로그축은 배수 비교와 양수 조건을 명시. 색각 대체, 직접 라벨·단위·focus, 작은 화면에서 mark/label overlap을 평가. 장식/강조를 무조건 제거하지 않고 이해 과업을 우선한다. 측정 결과·chart data·표시값을 대조.
## 실물
Matplotlib 3.10.8 Agg에서 ECDF PNG 생성과 PNG signature 확인. 수치 좌표의 전체 감사, 시각적 완성도, 실제 사용자 독해/접근성 검증은 NOT_RUN.

근거와 범위: `docs/refactoring-plan-v2/evidence/deep-science-20261230/`. 기존 전체 reference 검증과 독립 평가 미완료.
