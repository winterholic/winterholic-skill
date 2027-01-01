# 주문 실행: 목표 수량과 실제 체결
2026-12-31 · SEC [Executing an Order](https://www.investor.gov/introduction-investing/investing-basics/how-stock-markets-work/executing-order), [Order Types](https://www.investor.gov/introduction-investing/general-resources/news-alerts/alerts-bulletins/investor-bulletins-14) 공개 발췌 확인.
시그널/결정/제출/접수/부분체결/완료/취소/거절과 정산 구분. 마지막 체결가·호가 가격은 보장 아님. 모의 모델의 거래가능 시각, bid/ask depth, 주문 유형·세션/거래정지 및 가격 제한은 해당 거래소와 브로커 계약 확인. 실제 주문 없이 가상 평가만.
합성 매수 목표 100주, 결정가 10, 60주 10.2 체결, 잔여 40주 평가 종료가 11, 수수료 1이면 IS=60×.2+40×1+1=53. 매도 방향은 부호 반전, 명시 비용 별도. 잔여 수량의 평가 시각/가격을 미리 고정. 체결분 슬리피지와 전체 shortfall 구분, 비용 항목 이중 차감 금지.
VWAP/TWAP/POV/IS는 비교 기준과 목적이 다름. 제곱근 충격식의 파라미터는 시장별 추정치. 시장 조작이나 무허가 주문은 하지 않는다. 실제 브로커/시장 TCA 미실행.

## v3: 결정과 체결의 회계
Decision time의 목표 수량 Q, 비교 가격 P0, 실제 fills (q_i,p_i), 종료시 미체결 Q−Σq_i의 mark P_T. 매수는 Σq_i(p_i−P0)+(Q−Σq_i)(P_T−P0)+명시 비용; 매도는 가격차 부호만 반전하고 비용은 양수. target notional Q×P0으로 나눈 뒤 bp 환산. 목표 수량 변경/취소 시 원래 의도와 변경 이유·시점 및 별도 benchmark를 기록. 체결 평균은 수량 가중; fills 없는 경우 가격을 꾸며 넣지 않는다. 거래소 수수료·거래세·broker commission·리베이트, 환전 비용의 귀속 범위를 정의. 체결 가격에 이미 반영된 spread/impact를 다시 비용으로 더하면 중복. fill-only slippage와 전체 IS, arrival vs decision delay와 주문 취소 후 기회비용을 구분. 예를 들어 100주×10, 60주 10.2, 잔여 40주 mark 11, 비용 1이면 매수 53/1000=530bp, 매도 −510bp. 마크 시점이 달라지면 결과도 달라진다.
## v3: 실행 알고리즘의 적용 조건
VWAP는 거래량 분포를 추적하는 목적, TWAP은 시간 배분, POV는 실현/예측 volume과 참여 제약, IS는 비용과 timing risk의 목표. 시장 거래량을 미리 아는 것은 hindsight; 실제 거래량 분포의 예측 오류와 주문 자체의 영향, 시장 정지·휴장·부분 체결·경쟁/queue가 있다. 고정 ADV×POV는 예상 수용량이지 실시간 POV 구현 아님. 제곱근 모델은 volatility·Q/ADV·보정 계수의 정의와 표본 범위, 임시/영구 충격 및 주문 상관·변동하는 유동성에 의존. 일별 충격을 단순 합/평균하는 것과 전체 주문의 IS는 다름. 비용 저감과 completion/urgency의 tradeoff; 주문 크기·시점별 예상 체결 가능성/uncertainty를 분리.
## v3: 주문 수명과 실제 장애
SEC 주문 안내(2026-08-18 갱신)에서 market 주문의 체결가격 비보장, limit의 가격 제약과 미체결 가능성, stop의 trigger와 stop-limit의 미체결 위험, venue별 trigger 및 TIF 차이를 확인했다. 결정→제출→접수→working→부분체결→terminal status는 실제 exchange/broker의 order ID·execution ID와 연결. submit timeout은 미제출 확정이 아니고 cancel request는 cancel confirmation 아님. late fill/cancel race, 중복 execution report, correction/bust, 재연결 후 reconcile, 원주문/정정의 누적 수량 및 권한/한도 확인. 실제 외부 주문을 발행하지 않는 모의 검사만 이 저장소에서 실행.
실제 Knight Capital 2012-08-01 장애: SEC 2013-10-16 발표는 212 고객 주문 처리 중 45분 동안 수백만 잘못된 주문과 460m USD 초과 손실, 부적절한 체결 상태 및 risk controls를 기록. 이 사례는 실행 알고리즘의 가격 모델만으로 시스템 안전을 보장할 수 없음을 보여준다. 주문 수량·잔량·종합 exposure 및 거래 중지/경보·배포 후 검증을 별도 관리. 실제 시스템 재현이나 공격 실험 없음.
[W4-B 실행 사례](../../../docs/refactoring-plan-v3/pilots/trading-contracts/README.md)의 synthetic 9-test suite에서 signed IS·명시 비용·zero fill·invalid side 및 예상 수용량, stop/gap 반례를 확인했다. 실제 orderbook, broker, live execution 및 historical TCA 없음.
출처: https://www.investor.gov/introduction-investing/general-resources/news-alerts/alerts-bulletins/investor-bulletins-14 및 https://www.sec.gov/newsroom/press-releases/2013-222 관련 본문 2027-01-01 직접 확인. Harris/Kissell/Almgren-Chriss 전문 및 실제 calibration 미검증.
