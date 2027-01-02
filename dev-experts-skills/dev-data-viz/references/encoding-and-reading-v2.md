# 데이터 시각화: 질문과 읽기 비용
Vega-Lite [Encoding](https://vega.github.io/vega-lite/docs/encoding.html), [Scale](https://vega.github.io/vega-lite/docs/scale.html) 검색 발췌 확인: 데이터 필드와 mark의 위치/색/크기 등을 매핑, scale은 domain과 시각 range 연결.
## 선택
정확한 값 탐색은 표, 비교는 정렬된 막대/dot, 시간 변화는 line, 분포는 histogram/box/strip, 관계는 scatter. 막대 길이는 0 기준이 의미 보존에 중요; 변화량의 작은 차이는 dot/line 또는 명확한 축/범위로. log는 양수와 비율 해석, 0/음수 처리 정책 필요. 명목/순서/연속 색상과 색각·대조·직접 라벨.
## 정보
단위·분모·기간·결측·불확실성, 표본 수, aggregate와 raw 관계. 집계·binning·downsample은 패턴을 바꿀 수 있음. dual-axis의 임의 관계·3D 면적 왜곡, pie 과다 범주 주의. 탐색에는 filter/brush 및 선택 상태·reset·empty/loading; 설명에는 주장과 근거 표시.
## 검증
원본 값/합계와 mark 대조, scale/domain 및 missing policy, 좁은 화면·키보드·대체 표. wave12는 비율과 %p 산술만 검증. 실제 chart encoding/rendering·오독/렌더 성능은 미검증.

## v3 판단 — 숫자 의미와 시각적 해석을 일치시키기
비율을 기간/집단별로 합칠 때 분모가 다르면 비율의 단순 평균과 전체 비율이 다르다. 예: 1/1=100%, 9/99≈9.09%의 평균은 약 54.55%지만 전체 10/100은 10%. 차트의 grain, 집계 함수, denominator, missing vs zero를 정의하고 적절한 가중을 사용한다. 시계열에서 누락된 관측은 0으로 채우거나 무조건 선으로 연결하지 않는다. 보간 여부와 불확실성을 표현한다.
막대의 길이 비교에는 0 baseline을 기본으로 하고, 작은 차이는 점/선과 명시 축 범위로 표현한다. 분포의 heavy tail에는 로그축이 유용하지만 0/음수 처리와 상대 차이의 해석을 공개한다. 탐색용 차트는 중립 제목, 확정된 분석은 근거 있는 주장형 제목. 색만으로 차이를 전달하지 않고 label/shape/표/접근 가능한 요약을 제공한다.
대량 시계열 downsample은 원본의 극값·갭·이벤트를 지우지 않도록 질문에 맞는 min/max envelope 등의 방법을 비교하고 zoom 시 재조회. 공용 Python probe는 분모/누락 계산만 검증; 실제 chart 렌더·관찰자 평가 NOT_RUN.
