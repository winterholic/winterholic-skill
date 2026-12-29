# 데이터 grain과 진화 계약
한 행이 무엇을 나타내는지, identity/natural vs surrogate key, source timestamp/as_of/ingest time·revision을 정의. 같은 원천 데이터 수정인지 별도 관측인지 구분. unique/FK/check/not null은 실제 DB가 보장 가능한 계약을 보호. cross-row/외부 조건은 적절한 transaction/업무 검증이 필요하다. NULL의 의미(미입력/해당 없음/모름)는 도메인 요구에 맞게 명시하고 무의미한 sentinel과 혼동 금지.
3NF는 유용한 출발점이지만 event log/시계열/분석 star schema/문서 모델 등 다른 목적의 구조에 기계 적용 금지. 비정규화는 읽기/갱신/정합 비용, 재구성 가능성 비교. decimal/currency/timezone·정수 단위, 정밀도/반올림 정책을 고정.
migration: additive→backfill/dual-compatible→read/write switch→정합→deprecated 제거의 후보. 장시간 lock/table rewrite·동시 쓰기·중단 재개·이중 쓰기 불일치·구버전 app과 호환. rollback의 데이터 손실 가능성 및 실제 restore. fixture는 중복/누락/수정값·동시 업데이트·migration 중간 상태를 비교. DB/버전별 실제 실행 계획·락은 독립 측정. ERD/정적 검사만으로 데이터 정합 판정 금지.
