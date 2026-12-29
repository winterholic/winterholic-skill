# 공개 계약과 소비자 호환성
## 1. API surface
공개 API 목록(타입/함수/오류/이벤트/설정·확장점/직렬화), 지원 버전·실행 환경·thread safety/async/cancellation·resource ownership·기본값/부수효과/순서·안정성 등급. 내부 구현과 외부 contract를 분리. 최소 유용 API와 필요한 확장점부터; 향후 가능성만으로 플러그인/DI 층을 늘리지 않는다. 내부 코드의 이름이 공개 namespace에 노출되는지도 검사.
## 2. 호환성 축
| 축 | 위험 예시 |
|---|---|
| source | 함수 인자 변경, overload ambiguity, enum exhaustive 처리 |
| binary/ABI | 기존 컴파일 consumer의 심볼/레이아웃 불일치 |
| wire | 필드 타입/번호, 직렬화, unknown value 처리 |
| behavioral | default·정렬·오류 종류·retry/timeout·lifetime 변경 |
| package/runtime | import 경로·dependency/최저 버전/ABI 변경 |
추가 기능도 무조건 안전하지 않다. 새 필드/enum을 이전 client가 처리하는지, positional/keyword 호출과 subclass/extension, pagination/default 변화와 문서 계약을 검토. SemVer는 선언된 public API에 대한 버전 의사소통 규칙이지 호환성 검사 도구가 아니다. 지원/폐기 정책, deprecation warning, migration guide, version matrix, rollback/양방향 저장 호환을 확인. 보안 수정과 호환 의무 충돌 시 변경 범위·위험·전환을 명시.
## 3. 실제 소비자
독립 환경의 clean install→quickstart→정상 사용→오류/취소→확장→upgrade→rollback 가능한 범위. 실제 빌드한 배포물로 테스트하고 repo 내부 import/PYTHONPATH 편법을 피한다. SDK가 제공하는 예제/문서가 실제 artifact 버전과 일치하는지 확인. 외부 소비자가 기존 구현 변경 없이 실행하는지와 변경 비용. 독립 구현자에게 quickstart를 주고 질문·시간·오류를 기록. 의도적으로 breaking인 변경은 이전 소비자 실패와 migration 성공을 모두 증명.
## 4. 수락 과제
SDK-01 최소 SDK+두 consumer(기본/확장), SDK-02 source/wire/behavioral 호환 vs default 변경/삭제의 근접 실패, SDK-03 실제 package install·upgrade/migration/실패 진단. 합성 Python consumer fixture는 source/behavior 계약의 일부만 검사하며 ABI/패키지 install은 미실행.
## 5. 원전
[SemVer 2.0.0](https://semver.org/spec/v2.0.0.html), [Google AIP-180](https://google.aip.dev/180): 공개 API 선언, major 변경, source/wire/semantic 호환에 대한 규약. 공식 발췌 확인; Google API 특수 규약을 모든 언어 SDK의 강제 표준으로 적용하지 않는다. 후속: 실제 공개 SDK release/migration, consumer package matrix 및 언어별 ABI.

## 심층 판단과 검증
[evidence-deep-dive.md](evidence-deep-dive.md) — 원문 대조, 구현 반례, 제한적인 실행 fixture와 실제 검증의 경계. 관련 질문에서만 선택적으로 읽는다. staging 상태 유지.
