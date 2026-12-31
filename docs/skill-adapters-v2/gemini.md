# Gemini 플랫폼 API: 제공자 계약과 실행 범위
2026-12-31 · Google Cloud 공식 Gemini 플랫폼 페이지의 최근 공개 발췌 확인. 원본 세 스킬의 특정 모델 목록/SDK 최소 버전/API 경로는 고정된 최신값이 아니다. 이 가이드는 공식 스펙을 대체하지 않으며 실제 서비스 자격증명을 사용하지 않았다.

## gemini-agents-api
Managed Agents API는 agent 설정·관리 영역, Interactions API는 배포된 agent와의 실행/대화 영역을 다룬다. 공식 페이지는 managed agent 기능의 Pre-GA 제약을 안내하므로 project/region/entitlement·API 버전 및 기능 가용성을 확인. 읽기/리소스 생성·수정·삭제는 각각 권한/비용/효과가 다르다. 관리 작업은 사용자의 요청/승인 범위만, 최소 권한·비밀 비노출·대상 확인. 생성 성공과 agent의 실제 수행 성공은 별도. 삭제/변경은 별도 명시 권한.
[Agents overview](https://docs.cloud.google.com/gemini/platform/agents), [Managed Agents](https://docs.cloud.google.com/gemini/platform/build/managed-agents).

## gemini-api
SDK/API backend(개발자 API vs Google Cloud), 실제 package version·API version·모델/리전, 인증, 모델별 기능(멀티모달·structured output·tool calling 등), 단위/비용·쿼터·데이터 보존 정책을 선택. 기존 모델 ID 목록을 고정된 최신 목록으로 사용하지 않는다. 모델 교체는 동일 과업/모달리티·schema·오류/timeout·품질/비용 비교. 구조화 응답도 업무 계약·권한을 별도로 검사.
공식 페이지는 새로운 모델 세대 및 SDK 요건을 별도로 안내한다. [SDK](https://docs.cloud.google.com/gemini/platform/models/sdks), [Gemini 4 시작](https://docs.cloud.google.com/gemini/platform/models/start/get-started-with-gemini-4?hl=en), [Migration](https://docs.cloud.google.com/gemini/platform/models/migrate?hl=en). 과거 예제의 동작이나 최신 API 호환은 이 문서만으로 확정할 수 없다.

## gemini-interactions-api
대화 상태의 서버 저장 여부·retention/삭제, 이전 interaction과 새 요청의 관계, 생성/조회/진행/완료/오류·취소 상태를 확인. 공식 overview는 기본 저장, previous_interaction_id, background execution 등을 구별하며 실제 데이터 정책·기능 조건은 대상 계정/버전 확인. 접수는 완료가 아니고, 스트림 청크와 최종 결과의 증거가 다르다. 사용자가 제공한 민감정보는 최소화, 필요 시 저장 옵션과 실제 정책 확인. 외부 도구 실행/부작용은 요청 권한과 검증된 결과에 맞춰 처리.
[Interactions API overview](https://docs.cloud.google.com/gemini/platform/models/capabilities/interactions).
검증 과제: 승인된 격리 프로젝트의 합성 입력·정상/거부/timeout·상태 조회·비용/로그, 실제 지원 API별 테스트. 이번 라이브 API/SDK 호환/실행 미검증.
