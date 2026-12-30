# 외부 소비자를 기준으로 설계하는 SDK 계약

## public API가 실제 계약이다
SemVer 2.0.0(S08, §1, §3–8)은 공개 API 선언과 버전 증가, 배포한 버전의 불변을 규정한다. Google AIP-180(S09, Guidance/Adding components/Semantic changes)은 source/wire/semantic 호환성과 소비자 관찰 행위의 위험을 구분한다. AIP의 세부 규칙은 protobuf/JSON 기반의 다중 소비자 API 맥락이고 모든 SDK에 동일하게 강제하지 않는다. ABI와 package/runtime 축도 언어별 추가로 검증한다.

| 변경 | 표면상 | 기존 소비자의 실패 가능성 |
|---|---|---|
| optional pagination 추가 | signature 유지 | 기존 전체 반환이 첫 페이지만 반환 |
| default timeout 축소 | 타입 유지 | 장시간 요청이 실패 |
| enum 값 추가 | additive | exhaustive branch가 오류 |
| 오류 타입 변경 | 기능 동일 | 기존 retry/exception 처리 실패 |
| 재정렬/정렬 기준 변경 | 응답 schema 동일 | 순서 의존 consumer의 결과 변경 |

## 구현과 검증
새 기능은 기존 기본 행동을 보존하는 opt-in이 적합할 수 있다. public contract manifest에 type/namespace·default·error·side effect·resource lifetime·async cancel·retry 등을 기록. 최소 유용 API, 꼭 필요한 확장점, 실제 consumer의 문제를 기준으로 설계. 모든 내부 객체를 확장 포인트로 공개하지 않는다.
- baseline consumer는 기존 SDK artifact의 실제 설치와 문서로 작성. 동일 consumer를 candidate에 실행하여 기대 behavior를 확인.
- 신규 consumer는 선택 기능과 오류/취소/자원 해제·확장을 확인.
- wire/serialization, source/binary, package dependency/runtime, migration/rollback을 각각 검증한다. 테스트가 통과해도 공개 API 변화의 의미를 리뷰.
- 의도적 breaking은 기존 소비자의 실패를 재현하고 migration으로 성공시켜 근거 제공. 버전명만 변경해서 호환이 확보되는 것은 아니다.

공유 fixture는 독자 작성된 in-memory JS SDK와 두 소비자, 추가 pagination의 안전한 구현/위험한 구현을 대조한다. 실제 npm/Python/JVM 배포 artifact, ABI 및 독립 외부 사용자 DX는 미검증.

## 근거 범위
원문 접근 수준과 위치는 docs/refactoring-plan-v2/evidence/deep-native-20261230/source-registry.tsv 참조. 기존 reference 전체 및 실기기/독립 평가 미검증. 예시는 자체 작성.

## P-E 실제 실행 파일럿 (2026-12-30)
실제 로컬 npm tarball 3종을 생성하고 각각 별도 consumer 환경에 오프라인 설치했다. 기존 기본 전체 반환이 1.1.0에서 2개로 잘려 두 소비자 모두 실패했고 1.2.0은 opt-in limit과 기존 기본값을 모두 보존했다. 동일 API 이름과 성공 설치만으로 의미 호환을 판단하지 않는다. 실제 배포/ABI/독립 소비자·업그레이드 검증은 미실행. [실행 근거 및 한계](../../../evidence/phase3-pilot-e-native-sdk-20261230/audit.md). 독립 A/B/C 및 최종 수락 미실행.
