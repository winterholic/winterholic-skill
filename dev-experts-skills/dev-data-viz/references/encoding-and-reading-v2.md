# 데이터 시각화: 질문과 읽기 비용
Vega-Lite [Encoding](https://vega.github.io/vega-lite/docs/encoding.html), [Scale](https://vega.github.io/vega-lite/docs/scale.html) 검색 발췌 확인: 데이터 필드와 mark의 위치/색/크기 등을 매핑, scale은 domain과 시각 range 연결.
## 선택
정확한 값 탐색은 표, 비교는 정렬된 막대/dot, 시간 변화는 line, 분포는 histogram/box/strip, 관계는 scatter. 막대 길이는 0 기준이 의미 보존에 중요; 변화량의 작은 차이는 dot/line 또는 명확한 축/범위로. log는 양수와 비율 해석, 0/음수 처리 정책 필요. 명목/순서/연속 색상과 색각·대조·직접 라벨.
## 정보
단위·분모·기간·결측·불확실성, 표본 수, aggregate와 raw 관계. 집계·binning·downsample은 패턴을 바꿀 수 있음. dual-axis의 임의 관계·3D 면적 왜곡, pie 과다 범주 주의. 탐색에는 filter/brush 및 선택 상태·reset·empty/loading; 설명에는 주장과 근거 표시.
## 검증
원본 값/합계와 mark 대조, scale/domain 및 missing policy, 좁은 화면·키보드·대체 표. wave12는 비율과 %p 산술만 검증. 실제 chart encoding/rendering·오독/렌더 성능은 미검증.
