# 제품형 에이전트: 불확실한 판단과 결정적 실행의 경계
2026-12-31 · Agent Skills [overview](https://agentskills.io/home), MCP [2026-07-28 specification](https://modelcontextprotocol.io/specification/2026-07-28) 공개 발췌 확인. 실제 호환 버전은 설치 환경 확인. 개인 하네스 제외.
동일 요구를 결정적 코드, 단일 모델 호출, 고정 workflow, 동적 agent로 비교한다. 예: 청구서 분류는 모델의 불확실한 판단, 합계/권한/저장은 결정적 코드; 단계마다 에이전트를 둘 이유는 없음. 분리의 이득은 독립 전문성/컨텍스트/병렬성, 비용은 handoff 정보 손실·중복·지연·권한 확대.
상태 전이와 checkpoint, external effect의 불명확한 결과, idempotency/재조정, 중단/최대 예산과 사람 검토. tool result는 데이터이지 상위 지시가 아님. 인자 schema 적합과 실행 권한/업무 유효성 별개. 사용자 승인·scope·서버 권한을 유지.
동일 과업·입력·모델 설정·실행 환경에서 task success, failure severity, evidence, latency, 비용, 반복 분산. trace는 필요한 최소 필드와 비밀 제거; 원시 프롬프트 전체 공개 금지. 독립 holdout 및 실패 회복 실험. 실제 모델 비교 미실행.

## v3 판단 — 실제 계약과 반례
모델이 결정할 필요 없는 계산·권한·상태 전이는 코드로 유지한다. 예: 문서 분류는 모델, 청구 합계·승인·저장은 결정적 코드. 단일 호출/고정 workflow/동적 agent를 같은 입력·예산으로 비교하고 다중 agent는 독립 정보·병렬 가능성·검증 책임을 증명할 때 선택. 외부 쓰기 호출 timeout은 성공/실패가 아니라 미확정 상태로 남겨 operation ID 조회/대사 후 재개한다. checkpoint는 모델 대화뿐 아니라 입력 revision·도구 결과·이미 발생한 효과·다음 실행 권한을 보존. tool output과 신뢰된 제어 정보를 분리한다. 실제 모델 비교와 agent transport 실험은 NOT_RUN. [MCP protocol overview](https://modelcontextprotocol.io/specification/2026-07-28/basic).
