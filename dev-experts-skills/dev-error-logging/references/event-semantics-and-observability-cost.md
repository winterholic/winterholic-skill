# 관측 이벤트와 진단 가능성
로그는 사실의 기록, metric은 집계, trace는 작업의 인과/시간 흐름이다. event name/version, timestamp/observed_at, component/artifact, correlation, operation outcome/reason, retry 여부와 안전한 context. 요청 수락·실제 처리·저장 완료의 event를 구분. 로그 수준은 사용자 영향과 운영 조치에 맞춰 결정.
## 비용과 개인정보
기계 검색 가능한 구조와 사람이 읽는 개발 로그는 목적에 따라 공존. 고카디널리티 ID는 적절한 저장소/검색에 사용하고 metric label 무한 증식 피함. sampling은 중요한 실패·희귀 사건의 관측을 잃을 수 있으며 누락 표시 필요. 비밀번호·토큰·개인정보·원문 payload를 기본적으로 제외하고 필요한 필드만 허가. 오류 stack의 민감 context와 외부 sink 권한도 관리.
## 검증
합성 요청의 단계별 correlation, retry와 최종 실패, 비밀 필드 제외, sink 장애/드롭·retention, 실제 사용자 오류와 연결. 로그가 없다는 사실을 정상으로 간주하지 않는다. 예제 schema는 실제 관측 플랫폼의 전달 보증 아님.
