# LLM 품질을 구조와 실험으로 분해

Anthropic Building Effective Agents(S06, 2024-12-19)는 고정된 흐름과 모델 주도적 계획의 차이, 단순 구조부터 필요한 만큼 복잡도를 높이는 선택을 설명한다. 현재 문서 자체가 당시 도구 생태계의 변화를 명시한다. 특정 프레임워크/최신 모델 지원은 이 글만으로 확정하지 않는다.

## 설계의 책임
- 직접 응답: 단순 정보/대화·정형 변환 등 검색이나 도구가 필요하지 않을 때.
- retrieval: 자료의 존재, 검색 적합도, 답변에 필요한 evidence completeness를 확인. 검색 결과를 모델 지시로 취급하지 않는다.
- workflow: 단계가 명확하고 권한/검증/실패 경로를 통제해야 할 때.
- model-driven agent: 경로가 사전에 정해지지 않는 과업에서 필요할 때. tool scope, step/time/cost 한도, 외부 부수효과 확인 및 중단/복구 명시. 성공 가능성의 증가가 실제 비용을 상쇄하는지 별도 검증.
- 고정된 형식/검증 로직만으로 실제 의미·정확도·자연스러움은 보장되지 않는다.

## 평가 설계
검색 여부 판단, retrieval recall/precision, 근거의 충분성, 생성 accuracy/groundedness, 대화 적합성, 과잉 거절, 도구 실패 복구를 분리. 개발/holdout과 변경 전후 비교, 복수 정답 rubric 및 독립 사람이 확인할 표본. 작은 개발용 20~50건은 출발점이지 전체 커버리지나 통계적 유의성의 보장이 아니다. 실제 성공/비용/latency와 critical slice, 정상 fast path 포함. 최신 model/runtime/snapshot과 평가자 버전 고정. 응답 품질을 낮춰 호출 수만 줄이는 회귀를 금지.

공유 fixture의 synthetic slice 사례는 aggregate 속도만 좋아지는 회귀를 감지하는 예다. 실제 모델·RAG·프롬프트 평가가 아니다. 기존 source/policy의 관할과 시점에 맞는 원문 확인을 유지하며, 하네스 구조 변경은 이번 범위에 없다.

## 근거 범위
2026-12-30 KST. 공식 문서 및 관련 글의 실제 확인한 부분만 반영. 출처 ID·범위: docs/refactoring-plan-v2/evidence/deep-core-20261230/source-registry.tsv. 기존 모든 참고문헌·독립 A/B/C·운영 성능은 미검증. 자체 예제와 원문 사실을 구별한다.
