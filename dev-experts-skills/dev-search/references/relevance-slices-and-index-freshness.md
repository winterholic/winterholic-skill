# 검색 적합도와 freshness
## query 유형
정확한 ID/종목명·prefix/autocomplete·오타·한국어 조사/복합어·의미 탐색·필터/권한·freshness 요구를 구분. exact match/keyword/LIKE·trigram/BM25/형태소 분석/벡터/hybrid가 각기 유효할 수 있다. 한국어라고 무조건 nori를 강제하지 말고 식별자, 사용자 용어/compound 및 실제 query set으로 비교. 검색 index가 secondary store인 경우 원천 권한·수정/삭제·refresh/reindex/alias 전환과 복구를 확인.
## ranking
BM25는 lexical matching, vector는 의미 유사도 후보; 둘 다 relevant 판단을 보장하지 않는다. RRF는 각 rank 기반 결합으로 점수 척도를 정규화하는 부담을 줄이나 rank window/constant·누락 후보에 민감하다. [Elastic RRF](https://www.elastic.co/docs/reference/elasticsearch/rest-apis/reciprocal-rank-fusion). reranking은 후보 범위의 recall을 넘어서지 못하며 latency/cost를 더한다. 사용자 권한은 검색 결과 및 snippet/집계에서 일관되게 적용.
## 평가
쿼리별 독립 relevance label, exact/nav/ambiguous/semantic/no-result/fresh/한국어·권한 slice. recall@k는 후보 coverage, MRR은 첫 relevant 위치, nDCG는 graded relevance의 순위 품질; label 불완전성을 기록. [Elastic rank evaluation](https://www.elastic.co/docs/reference/elasticsearch/rest-apis/search-rank-eval). 검색 시점/버전/model hash/분석기/인덱스 snapshot, query latency/비용과 무응답. 데이터 변화/삭제 반영 SLA. 합성 rank fixture는 계산만 검산, 실제 relevance의 개선은 미검증.
