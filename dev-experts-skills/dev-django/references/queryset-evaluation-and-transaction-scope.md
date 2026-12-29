# QuerySet 평가와 트랜잭션
QuerySet 생성/조합과 실제 평가(반복, list, 일부 slicing, bool 등)는 구분. 결과 cache 여부/iterator 동작은 실제 버전 확인. select_related는 단일값 관계 join 후보, prefetch_related는 별도 조회와 Python 조합으로 다중 관계에 적합할 수 있다. 큰 IN/메모리·관계 filter와 prefetch cache 활용·query 사이 일관성. annotate의 join fanout·distinct와 aggregate 정확성. [Django QuerySet reference](https://docs.djangoproject.com/en/dev/ref/models/querysets/) 개발판 문서의 API는 운영 버전 문서와 대조.
## transaction
atomic block의 nested savepoint 및 exception 처리, commit 후 callback·외부 side effect; request-wide transaction과 streaming 생성 시점의 차이를 실제 설정에서 확인. update/F expression의 원자적 DB 처리 vs Python read-modify-write, select_for_update의 backend 지원. bulk operation은 model save/signal과 다른 동작 가능. migration은 lock/data migration·구버전 앱 호환과 restore. admin은 내부 업무 도구 후보이며 권한/감사·사용성/운영 비용이 있는 실제 제품 표면.
## 검증
assertNumQueries를 실제 대표 cardinality와 결합. list/detail/aggregate 결과, empty/null, concurrent update, migration, rollback/on_commit, 실제 DB별 behavior. 단위 테스트 통과를 production query performance로 바꾸지 않는다. 실제 Django/DB 환경 미실행.
