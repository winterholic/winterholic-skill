# 소비자 중심 검증과 배포
## DX
새 작업자가 문서만 보고 clean environment에서 install→hello world→의미 있는 작업→오류 복구→plugin 추가를 수행. quickstart는 실제 published artifact 또는 동일 RC package를 소비해야 하며 repo 내부 경로/PYTHONPATH/workspace symlink로 빠진 파일을 숨기지 않는다. 설치 시간·실패 지점·질문·진단 메시지·성공 기준. 내부 unit test와 consumer test를 구분한다.
## 호환성/배포
공개 export snapshot·type checker/ABI checker·behavior fixture·wire/schema migration, 기존 consumers의 pin/upgrade/downgrade, deprecated 대안. 언어와 배포 환경에 따라 ABI 검사의 적용 여부를 선언. clean build, package contents/hash, manifest/dependencies/lock 또는 지원 범위, license/SBOM·provenance·supported OS/runtime, artifact와 Git commit 연결. registry에 실제 publish는 권한 있는 별도 작업.
SDK-01 두 독립 consumer의 provider/adapter 사용 및 취소/오류. SDK-02 호환/비호환 사례, old consumer 및 migration. SDK-03 독립 quickstart 및 장애 해결. 합성 symbol diff만으로 binary/behavior/data compatibility 통과 금지. 실제 설치·호환성 증거 없으면 NOT_RUN.
## 결정 사례
새 optional parameter는 흔히 source compatible이지만 기본 동작 변경, positional overload, named args, reflection 등에서 깨질 수 있다. 공개 메서드 제거는 안정 API에서는 명백한 breaking 후보. 기존 오류 타입을 모두 generic exception으로 바꾸면 소비자 recovery를 깨뜨린다. API 표면과 기능 수를 줄이되 기존 계약은 유지하고 변경 의도를 기록한다.

## v3 실제 패키지 소비자 검증
테스트는 source tree import와 distribution artifact의 실제 설치를 구별. 예: npm pack 결과의 포함 파일/exports/manifest를 확인하고 별도 cwd의 consumer에 tarball을 install. workspace symlink나 NODE_PATH로 소스가 우연히 로드되는지 확인. package manager lifecycle, peer dependency, OS/runtime/module format/TypeScript declarations, conditional exports/import vs require·native ABI는 지원 범위에 따라 실제 matrix에서 검증. 구버전 package에서 실행된 consumer 그대로 신규 artifact를 설치하여 behavior를 검증하고, source compile과 binary run이 필요한 환경에서는 각각 시험. schema/data의 migration과 downgrade가 안전하지 않을 수 있으므로 이전 코드로 돌아가는 것과 데이터 rollback을 구분. release 문서의 예제도 실제 artifact를 이용하며, public package publish는 별도 승인/권한·provenance·지원 정책을 요구.
[실제 개발용 실험](../../../docs/refactoring-plan-v3/pilots/distributed-sdk-contracts/README.md)은 Node 22.16.0/npm 10.9.2에서 3개 ESM package를 실제 pack, 6개 독립 디렉터리로 offline install하고 기존 두 consumer 프로그램 실행. 1.0/1.1의 네 결과 및 2.0 B 성공, 2.0 A의 의도된 UnknownOutcome 실패를 포함한 6/6 기대 결과 확인. 2.0 A는 호환 PASS가 아니라 검증기가 break를 포착한 negative control이다. 실제 소비자는 사전에 작성된 두 프로그램이지 두 독립 사람/팀 아님. 별도 디렉터리 clean install이며 in-place upgrade/downgrade/registry publish/TypeScript·ABI/플러그인 또는 실제 네트워크 시험은 NOT_RUN. 후보 수락 전 독립 quickstart 및 A/B/C 평가 남음.
