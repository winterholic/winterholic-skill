# 검색: 후보 생성·순위 결합·평가를 분리한다

Elastic RRF 공식 S06(16–29,45–57,88–92행)은 독립 검색 결과의 rank를 이용한 결합과 rank window/constant를 설명한다. 특정 default나 검색 기능 지원은 해당 엔진 버전 확인. rank fusion의 단순성은 품질 보장의 뜻이 아니다.

## 설계 판단
정확한 종목 코드/문서 ID의 탐색은 exact match·정규화 별칭이 우선 후보. 일반 질문의 어휘 일치, 형태소/복합어, 의미 일치, 동의어, typo 등 유형별 후보를 분리한다. keyword·BM25·vector·hybrid의 선택은 실제 쿼리와 정답으로 평가. 같은 entity가 여러 index에 있다면 canonical ID·권한/시점·삭제 의미를 통합한다.
RRF 예시: lexical A,B와 vector C,B를 k=60으로 결합하면 B가 두 목록에서 기여를 받아 첫 결과가 된다. 두 목록에 없는 D는 결합으로 되살릴 수 없다. rank window, 후보 recall, 필터 시점, language slice와 비용을 비교. ranker 변경 전에 index refresh·원천 수신·권한·삭제 반영 문제를 배제.
nDCG는 graded relevance, MRR은 첫 유효 응답, recall@k는 후보 보존을 확인. 단일 평균으로 exact ID·한국어·미존재·권한·최신 문서 회귀를 가리지 않는다. 현재 검색 대상, query label/누락, snapshot, latency/error 및 zero-result를 같이 기록. 비정형 문서·snippet·facet·suggestion의 실제 접근 범위도 동일하게 검증한다.

## 실물
data_runtime_contracts.py는 합성 두 ranking의 RRF와 미검색 후보의 부재만 검사. Elasticsearch/OpenSearch/PG FTS, 실제 한국어 분석기, embedding/retriever/relevance benchmark 및 사용자 테스트는 NOT_RUN.

## 근거 범위
2026-12-30 KST. 실제 반환된 원전 부분, 미검증 항목과 실행 증거는 docs/refactoring-plan-v2/evidence/deep-data-20261230/에 기록. 전체 기존 참고문헌 및 독립 A/B/C 미검증.
