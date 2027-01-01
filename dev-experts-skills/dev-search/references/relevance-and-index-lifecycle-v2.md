# 검색 품질과 색인 운영을 분리한다
2026-12-31 · 전문 판단
Elastic [refresh](https://www.elastic.co/docs/reference/elasticsearch/rest-apis/refresh-parameter), [aliases](https://www.elastic.co/docs/manage-data/data-store/aliases) 공식 검색 발췌: refresh에 따른 검색 가시성/비용과 alias 전환. 실제 버전·deployment의 기본값과 지원 기능 확인.
## 검색 품질
exact identifier, prefix/autocomplete, 자연어 lexical, semantic, hybrid 등 사용자 의도별 선택. 한국어 Nori는 후보이지 제품명·오타·복합어·한영 혼합에 항상 최적 아님. query/index analyzer와 tokenizer·normalization·synonym의 일치 및 변경 비용. 검색 판단셋의 query, 정답 relevance, 실패 비용을 정의하고 recall@k/MRR/nDCG·zero result와 latency 측정. 인기 문서 편향·데이터 누수 방지.
## 색인
source-of-truth와 search projection의 소유권·허용 지연, 삭제/변경의 누락과 version. 단일 저장소로 사용하는 경우 권위·내구성·백업 계약이 필요. refresh는 검색 가시성이지 전체 durability 증명 아님. 강제 refresh의 처리량 비용. mapping 변경은 새 index→backfill→증분 변경 따라잡기→검색 품질/개수 비교→alias 전환→rollback 기간. 권한 필터는 실제 검색/조회 경계 모두에서 검증.
## 검증
자체 공개/합성 corpus의 질의별 기대 결과와 전후 순위·문서 정합; 색인 삭제/갱신·rollback. 이번 Elastic/Nori/실제 검색 평가 미실행.

## v3 판단 — 검색 전환의 정합성과 판단셋
[Elastic aliases](https://www.elastic.co/docs/manage-data/data-store/aliases) 공식 문서. 기존 alias를 제거하고 새 index를 추가하는 묶음 작업에서도 일부 action 실패 응답을 확인해야 하며, 해당 API의 must_exist 등 조건을 통해 필요한 제거 실패 시 전환 전체 실패를 요구할 수 있다(버전 확인). alias 교체가 원본 projection의 데이터 일치를 보장하지 않는다. backfill 중 발생한 update/delete를 따라잡고 revision/누락·권한·질의 품질을 대조한 후 전환, 이전 projection을 유지하는 동안 쓰기 권위와 rollback 이후의 갱신 누락 방지를 정의한다.
검색 평가를 단일 인기 키워드로 끝내지 않는다. exact ID/한글 조사·복합어/영문 혼용/오타/의미 검색/결과 없음 등을 실제 목적에 따라 나누고, 판단셋에 대한 Recall@k·MRR·nDCG 및 latency를 비교한다. analyzer 개선은 exact identifier와 일반 문서에서 다른 결론일 수 있다. 깊은 순회는 stable tie-breaker 및 변경 중 일관성 계약 필요; search_after만으로 snapshot 보장하지 않는다.
실행: 공용 revision/coverage probe는 projection 재구축의 일부 논리만 검증. Elastic/Nori 실제 분석기, 검색 성능, alias API 미실행.
