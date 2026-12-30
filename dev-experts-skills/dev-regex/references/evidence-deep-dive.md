# 정규표현식: 텍스트 계약과 엔진의 차이
Python re 문서 S10 7–12행은 Unicode str와 bytes 패턴을 혼합할 수 없음을 설명한다. 실제 설치 Python에서 문자 클래스의 Unicode/ASCII 차이를 확인했다.
## 선택
텍스트의 byte/code point/grapheme, normalization, locale, newline, literal substring, fullmatch의 의도를 정의한다. 예: 두 자리 ASCII ID의 조건과 Unicode 숫자 두 자리의 조건은 다르다. Python re의 Unicode 기본 숫자 클래스는 전각 숫자를 허용하고 ASCII flag는 거부한다. 사용자 입력 이름/본문을 임의로 정규화하지 않고 식별자·검색·표시의 정책을 구분. NFC가 시각적으로 같은 모든 표현이나 grapheme 경계를 통합하는 것은 아니다.
단순 literal은 문자열 API, 날짜·구조화 문서는 적합한 parser, 패턴은 정해진 형식의 matcher 후보. 엔진별 지원 문법, 정상 입력 규모, 자원 제한 및 오류 응답의 계약을 확인. 서비스에서 위험 패턴의 공격 재현·부하 생성은 하지 않으며 검증된 bounded matcher와 입력 길이 정책을 검토. 길이 고정 기준으로 복잡도를 판단하지 않는다.
## 실물
Python re에서 전각 １２의 Unicode fullmatch 성공, ASCII fullmatch 거부, NFC의 e+결합악센트→é 비교. 다른 엔진·grapheme 처리·성능 또는 모든 입력 안전성은 NOT_RUN.

근거와 범위: `docs/refactoring-plan-v2/evidence/deep-science-20261230/`. 기존 전체 reference 검증과 독립 평가 미완료.
