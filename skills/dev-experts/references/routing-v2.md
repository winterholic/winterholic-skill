# DEV 직행과 실제 증거
활성 91 전문가+router 및 파일 존재를 대조; 신규 DEV 6종 IMPLEMENTED_UNVALIDATED는 명시적 평가만. 스택 명확하면 직행, 반복 오류는 실제 재현/원인 먼저. 제품 에이전트 아키텍처는 agentic-architecture, 개인 하네스는 기존 하네스 경계 유지. 실행 영수증은 수정 대상과 동일 revision/환경의 증거, 실제 실행과 mock 구분. 필요한 검증만 위험 기반으로 선택. 사용자 승인 범위 내 작업, 위험한 외부 영향/권한 위반 금지. 실제 설치/모델 라우팅 미검증.

## v3 판단 — 실제 계약과 반례
Spring API 필드 추가는 우선 API contract와 소비자 호환을 검토하며 자동으로 MSA/DDD 재설계를 요구하지 않는다. 결제 변경은 payment ledger, auth, event/transaction 경계가 핵심이고 단순 로깅 수정은 해당 관측 스킬만으로 충분할 수 있다. 주/보조 역할을 책임별로 선택하고 동일 검증을 반복시키지 않는다. 실제 설치 catalog와 파일을 대조하고 미설치/후보는 별도 표시. 위임 실패·도구 부재 시 직접 가능한 범위와 미검증 영역을 구분한다. 독립 route benchmark NOT_RUN.
