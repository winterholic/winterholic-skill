# 정규식은 문자열 언어의 계약
기존 Python re 및 engine 앵커 유지(이번 원문 전문 미확인).
## 의미
search/match/fullmatch, anchor와 multiline, dot과 newline, greedy/lazy, capture/named group의 결과. 입력이 literal이면 engine에 맞게 escape하고 패턴과 replacement의 escape 계약을 구별. Unicode code point/grapheme, normalization, casefold 및 ASCII 모드 차이. 사용 목적이 전체 입력 검증인지 부분 검색인지 명확히.
## 비용
engine별 backtracking/선형 시간 계열의 기능 차이, 반복·alternation·길이와 모호성. 복잡한 데이터는 parser 또는 단순 문자열 함수 후보. 사용자 입력 길이/처리 시간 제한과 지원 engine의 timeout 정책, 실패 시 업무 처리. 실제 외부 요청이나 공격 재현 대신 자체 작은 정상/반례 입력을 검증. 정규식이 맞아도 업무 의미(예: 날짜의 실제 유효성)는 별도 검사.
## 검증
고정 positive/negative, Unicode/공백/개행/빈 값, escape·literal 경계와 전체 일치. fixture는 정상적인 literal 식별자·문자열 정규화 검증, 성능 한계/공격 시나리오 미실행.

## v3 판단 — 적용 조건과 실패 반례
전체 검증은 fullmatch와 search의 차이를 확인. $는 일부 엔진에서 마지막 newline 앞도 허용한다. literal pattern escape와 replacement escape는 별개이며 Python replacement 함수 반환은 literal이다. Unicode normalization은 표시와 식별자 정책을 나누고 무조건 정규화하여 서로 다른 ID를 합치지 않는다. 입력 길이·모호한 반복·engine 기능의 tradeoff를 보고 단순 파서도 선택. 정상/비매치/빈값/Unicode/개행을 검증.
