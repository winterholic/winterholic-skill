# 검색 품질과 색인 운영을 분리한다
2026-12-31 · 전문 판단
Elastic [refresh](https://www.elastic.co/docs/reference/elasticsearch/rest-apis/refresh-parameter), [aliases](https://www.elastic.co/docs/manage-data/data-store/aliases) 공식 검색 발췌: refresh에 따른 검색 가시성/비용과 alias 전환. 실제 버전·deployment의 기본값과 지원 기능 확인.
## 검색 품질
exact identifier, prefix/autocomplete, 자연어 lexical, semantic, hybrid 등 사용자 의도별 선택. 한국어 Nori는 후보이지 제품명·오타·복합어·한영 혼합에 항상 최적 아님. query/index analyzer와 tokenizer·normalization·synonym의 일치 및 변경 비용. 검색 판단셋의 query, 정답 relevance, 실패 비용을 정의하고 recall@k/MRR/nDCG·zero result와 latency 측정. 인기 문서 편향·데이터 누수 방지.
## 색인
source-of-truth와 search projection의 소유권·허용 지연, 삭제/변경의 누락과 version. 단일 저장소로 사용하는 경우 권위·내구성·백업 계약이 필요. refresh는 검색 가시성이지 전체 durability 증명 아님. 강제 refresh의 처리량 비용. mapping 변경은 새 index→backfill→증분 변경 따라잡기→검색 품질/개수 비교→alias 전환→rollback 기간. 권한 필터는 실제 검색/조회 경계 모두에서 검증.
## 검증
자체 공개/합성 corpus의 질의별 기대 결과와 전후 순위·문서 정합; 색인 삭제/갱신·rollback. 이번 Elastic/Nori/실제 검색 평가 미실행.
