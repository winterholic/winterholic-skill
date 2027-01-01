# 자금 조달의 가격과 계약 조건
2026-12-31 · 전문 판단
YC [SAFE](https://www.ycombinator.com/safe) 및 [conversion calculator](https://www.ycombinator.com/safe/calculator) 공식 검색 발췌 확인. 특정 YC post-money cap SAFE의 지분 근사는 투자금/cap이며 실제 전환은 priced round·pool·다른 증권·정의에 좌우된다. 모든 국가/계약에 일반화 금지.
## 합성 지분
기존 주주 100%, pre-money 800, 신규 200이면 신규 20%, 기존 80% (단순 priced round, pool/기존 증권 제외). 다음 round에서 추가 25% 신규 발행 시 처음 기존 주주 60%. 20%+25%=45% 희석이 아닌 40% 누적 희석. post-money SAFE cap 1000, 투자 100의 단순 cap 기준 10%는 신규 round 전 기준이며 실제 계약과 전환 계산 별도.
## 경제권·통제권
valuation, liquidation preference/participation, option pool, anti-dilution, pro-rata, board/veto, 정보권, 의무/종료. 합성 exit에서 각 클래스 분배의 순서 및 전환 선택을 따로 계산하고 headline valuation만 비교하지 않는다. 법률/세무와 실제 자본구조는 전문 검토.
## 투자자 증거
제품/시장/매출·사용자·성장·현금·팀의 관측 사실과 예측 구분, 데이터룸 접근권한·고객 기밀, 가정과 출처. 자금 사용처를 달성해야 할 증거·기간과 연결하고 실패 시 대응. 허위 실적·확정되지 않은 계약/투자 확약 표시 금지. 실제 자금 모집/계약 없음.

## v3: 지분 분모와 exit 분배의 차이
단순 primary priced round에서 pre V, investment I, post V+I, 신규 투자자 I/(V+I). 기존 주주가 전부 founder이고 기존 pool/전환증권 없으며 새 pool이 post 기준 p이고 기존 주주가 부담하면 founder V/(V+I)−p. 예 A 8+2, pool10% →70%; B 12+2, pool20% →65.714%. 기존 15% 예시는 70.714%라 A보다 높았으므로 반례를 수정했다. `dilution.py`는 이 모형만 계산하며 불가능한 pool 거부. 실제 cap table은 issued/outstanding·fully diluted, 기존 options/warrants·promised options, 여러 투자자, primary/secondary, 새 pool 증가분과 증권별 전환/round price를 개별 반영. secondary 매각대금은 회사 현금 유입이 아니다. 순차 희석은 같은 주주 기준 곱셈이며 신규 발행 외 이전/행사도 있으면 별도.
YC post-money cap SAFE의 investment/cap 근사는 cap이 적용되는 조건에서 신규 priced-round 자금·증가 pool 전의 지분 기준. YC 공식 계산기의 설명: round price가 더 유리하면 그 가격으로 전환할 수 있고, 기존 pool과 증가 pool의 희석 효과가 다르다. 이 저장소의 단순 priced_round는 SAFE, 할인·MFN, pro rata, 여러 증권을 모델링하지 않는다. 국가·계약서 정의/수정 조항의 차이가 크므로 실제 계산은 counsel과 현행 계약/원장으로 검증.
Exit 지급액은 지분율×enterprise value로 계산하지 않음. 부채·비용·우선권 등을 반영한 distributable equity와 클래스별 seniority/participation·cap·전환 선택. 단일 1x nonparticipating 투자2, ownership20%, 다른 청구권 없다는 가상에서 분배 가능5이면 max(min(2,5),.2×5)=2, 20이면4. 참여형·다중 seniority에는 다른 waterfall. 경제권과 board·veto·정보권, 후속 조달 및 직원 보상 영향은 별도. 조달 규모는 확정되지 않은 수금·개발/판매 리스크와 다음 milestone 및 runway 시나리오로 판단. 투자자 자료의 실제 매출/계약/사용·예측과 근거 및 데이터 권한을 구분.
출처 https://www.ycombinator.com/safe/calculator 관련 FAQ 본문 직접 확인(2027-01-02). [실행 사례](../../../docs/refactoring-plan-v3/pilots/leadership-finance-contracts/README.md). 실제 계약·법률·세무·SAFE 전환/청산 도구 검증 없음.
