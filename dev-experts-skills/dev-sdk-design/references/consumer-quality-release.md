# 소비자 중심 검증과 배포
## DX
새 작업자가 문서만 보고 clean environment에서 install→hello world→의미 있는 작업→오류 복구→plugin 추가를 수행. quickstart는 실제 published artifact 또는 동일 RC package를 소비해야 하며 repo 내부 경로/PYTHONPATH/workspace symlink로 빠진 파일을 숨기지 않는다. 설치 시간·실패 지점·질문·진단 메시지·성공 기준. 내부 unit test와 consumer test를 구분한다.
## 호환성/배포
공개 export snapshot·type checker/ABI checker·behavior fixture·wire/schema migration, 기존 consumers의 pin/upgrade/downgrade, deprecated 대안. 언어와 배포 환경에 따라 ABI 검사의 적용 여부를 선언. clean build, package contents/hash, manifest/dependencies/lock 또는 지원 범위, license/SBOM·provenance·supported OS/runtime, artifact와 Git commit 연결. registry에 실제 publish는 권한 있는 별도 작업.
SDK-01 두 독립 consumer의 provider/adapter 사용 및 취소/오류. SDK-02 호환/비호환 사례, old consumer 및 migration. SDK-03 독립 quickstart 및 장애 해결. 합성 symbol diff만으로 binary/behavior/data compatibility 통과 금지. 실제 설치·호환성 증거 없으면 NOT_RUN.
## 결정 사례
새 optional parameter는 흔히 source compatible이지만 기본 동작 변경, positional overload, named args, reflection 등에서 깨질 수 있다. 공개 메서드 제거는 안정 API에서는 명백한 breaking 후보. 기존 오류 타입을 모두 generic exception으로 바꾸면 소비자 recovery를 깨뜨린다. API 표면과 기능 수를 줄이되 기존 계약은 유지하고 변경 의도를 기록한다.
