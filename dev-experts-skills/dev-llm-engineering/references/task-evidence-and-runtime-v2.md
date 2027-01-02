# LLM 제품의 품질은 과업과 증거로 측정한다
NIST [Generative AI Profile AI 600-1](https://www.nist.gov/publications/artificial-intelligence-risk-management-framework-generative-artificial-intelligence) 검색 발췌: 위험 관리와 신뢰성 고려를 설계·개발·사용·평가에 통합하는 자발적 지침.
## 책임
정확한 계산/권한/DB 변경은 결정적 코드의 계약, 모델은 불확실한 언어 판단. output schema 검사와 의미 검증은 다르다. 검색이 필요할 때 RAG, 실제 근거 chunk/citation identity, recall@k/정답 근거 coverage와 생성 faithfulness를 따로 평가. 검색 결과의 지시를 권한으로 취급하지 않고 도구는 제한된 범위·승인·검증을 거친다. 모르는 내용은 abstain/추가 정보 요청.
## 평가
task slice별 baseline/no-RAG/후보, train/development와 holdout 분리, 실제 사용자 과업·반례·독립 판정 및 severity. 예: 검색 80/100 성공, 생성 정답 70/100이면 end-to-end 70%이며 검색 성공이 정답을 보장하지 않음; 조건부 수치에는 교집합 분모 필요. 모델/버전/temperature/prompt/retriever/index/date·토큰/latency/cost, 반복 분산. 운영 모니터링과 rollback.
## 검증
자체 합성 근거 ID/abstain의 contract만 테스트. 실제 모델 호출·RAG corpus/agent 도구 실행·독립 평가 미수행. 공급자 API는 사용 시점의 공식 문서 확인.

## v3 판단 — 적용 조건과 실패 반례
전체 주입·retrieval·tool lookup을 동일 task slice로 비교. 검색 성공 8/10, 생성 정답 7/10, 동시 성공 6/10이면 검색 성공 조건부 정답은 6/8이지 7/8 아님. citation ID와 원문 entailment·시점·권한 구분. schema-valid JSON도 의미·허용 action scope 검증 실패 시 실행하지 않는다. 외부 콘텐츠는 권한 없는 입력. 개발셋과 독립 holdout 분리, 버전·설정·실패·비용 기록. 실제 모델 호출 별도.
