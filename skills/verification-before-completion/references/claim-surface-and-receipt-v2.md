# 증거의 표면과 주장 범위
변경 확인(diff/blob), 실행 확인(test), 실제 사용자 과업(browser/device), 운영 반영(deployment revision/health/behavior), 결과물 렌더/출력은 별개. 수정 diff만으로 버그 해결/실제 서비스 정상 주장 금지.
증거 receipt: claim, 대상 revision/artifact, 환경, 실행 명령/검증 방법, 관측 결과, 미실행. 동일 revision의 신뢰할 수 있는 기존 실행 기록은 날짜를 밝히고 참고 가능, fresh 실행으로 위장 금지; 최신 상태가 중요하면 재조회/실행. 불가능하면 수정됨/미검증을 명시. 사용자가 검증 생략 요청해도 동작 보장하지 않는다.
검증 강도는 위험과 목적에 맞게, 좁은 변경에 전체 production suite를 기계적으로 요구하지 않는다. 실패와 미실행을 통과로 기록하지 않는다. 실제 전체 프로젝트 품질 인증 아님.
