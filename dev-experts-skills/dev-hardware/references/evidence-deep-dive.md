# 하드웨어: workload 병목과 장치 검증을 구분
이번 pass에서 특정 CPU/GPU 모델의 제조사 문서·벤치마크를 직접 확인하지 않았다. 아래는 기존 reference에 대한 일반 설계 보강이며 제품 순위나 구매 추천이 아니다.
## 용량의 분해
동일 메모리 용량이라도 weight/working set/activation/temp·OS reserve, bandwidth·device 지원과 동시 작업에 따라 결과가 달라진다. LLM prefill과 decode, 영상 decode/encode, 렌더링 geometry/pixel, build의 CPU/IO를 서로 다른 workload로 취급. 통합 메모리와 전용 VRAM의 물리 공유 여부를 확인해 중복 합산하지 않는다. 예: 사용 중인 memory와 peak 순간의 추가 요구, backend의 offload/copy 및 thermal throttling을 함께 기록.
비교할 장치의 정확한 SKU, OS/backend/driver, 전력·쿨링·memory configuration, 동일 모델/품질/입력, cold/warm, p50/tail·실패·소음을 명시. 중고 점검의 10분 stress는 초기 증거일 뿐 장기 신뢰성·보증을 대체하지 않는다. 전원/케이블/전기적 안전은 실제 제조사 요구와 전문 검토를 우선.
## 검증
현재 물리 장비 및 비교 제품 없음. 실제 성능·온도·전력·부품 호환·장기 신뢰성 NOT_RUN. 구매 전 제조사 및 대상 workload의 실측을 조사할 항목으로 남긴다.

근거와 범위: `docs/refactoring-plan-v2/evidence/deep-science-20261230/`. 기존 전체 reference 검증과 독립 평가 미완료.
