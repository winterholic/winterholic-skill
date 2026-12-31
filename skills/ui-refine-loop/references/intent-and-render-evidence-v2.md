# 화면 개선: 의도와 측정의 결합
기존 T0/TS/T2, geometry gate와 last-good rollback 유지. [WCAG 2.2 Reflow](https://www.w3.org/WAI/WCAG22/Understanding/reflow) 및 [Focus Visible](https://www.w3.org/WAI/WCAG22/Understanding/focus-visible) 공개 발췌 확인.
결함(잘림·겹침·기능/접근성 실패)과 시각적 가설(위계·강조·리듬·밀도·브랜드)을 분리. 카드가 많다고 무조건 제거하지 않는다. 정보의 독립 단위·상호작용·중요도를 기준으로 containment를 선택. 고밀도 터미널과 감성 랜딩의 적절한 여백은 다르다. 동일 사용자 과업·상태·viewport에서 전후, 변경 의도와 불변 기능, 실제 스크린샷/계측/키보드·데이터. 시각적 판단은 기계 지표가 대신하지 않는다.
전체 페이지와 자체 스크롤 표의 범위 구분. 위험한 회귀면 last-good 유지. 실제 독립 미감/사용성 평가 미실행.
