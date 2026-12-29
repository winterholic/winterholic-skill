# 응답 품질과 실행 제약을 함께 평가
## 1. 실패를 먼저 분해
실패 지점: 사용자 의도/대화 맥락 → query/검색 필요 여부 → 후보 검색·rank → context/prompt → generation/tool → 후처리·표시. 검색이 실패했는데 모델 크기만 올리거나, 실제 검색은 성공했는데 응답이 틀린 문제를 recall 하나로 평가하지 않는다. 질문이 단순 인사/일상 대화인 경우 RAG·도구를 추가하는 것이 오히려 비용/부자연스러움이 될 수 있다. 검색 필요/불필요/자료 부족/오류/여러 턴을 별도 태그. 답변 품질은 정보 정확성·근거·과업 달성·대화 자연스러움·거절/불확실성으로 구분.
## 2. 실험 설계
같은 model/runtime/version/seed 정책·질문·원문 snapshot, 동일 환경에서 A 기본, B 현재, C 변경 구조. retrieval recall@k/근거 적합도, generator correctness/grounding/정서적 적합성, tool call 수·TTFT·end-to-end·실패율·비용 분리. 모델이 호출되지 않은 정상 fast path도 분모에 포함. 전체 평균 개선이 핵심 과제나 안전의 퇴보를 가리지 않도록 slice를 사전 정의한다. 정답이 복수인 창작/일상 대화는 관찰 가능한 rubric 및 독립 평가. 모델 기반 채점은 판단 오류·순서 편향·인용 확인·사람과 불일치를 기록.
## 3. 런타임 경계
모델 선택은 task quality/비용/latency/개인정보/지원 조건의 Pareto. 로컬이라면 별도 on-device-ai 전문 판단(현재 staging 후보)에서 weight/KV/runtime/기기·실측. generation/embedding은 목적·품질·자원 경쟁을 분리. [Core ML 성능 리포트](https://developer.apple.com/documentation/coreml/analyzing-a-core-ml-model-s-performance-in-xcode)는 장치와 compute 구성별 비교의 원전이지만 앱 응답 정확도까지 입증하지 않는다. 실제 모델과 검색 코퍼스 없이 benchmark fixture의 성공을 LLM 성능 증거로 쓰지 않는다. 사용자 데이터/권한과 원문 신뢰 경계를 기존대로 보존.
