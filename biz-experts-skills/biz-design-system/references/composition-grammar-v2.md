# 디자인 시스템의 조립 문법: 다양성을 통제하는 구조
2026-12-30 · 전문 판단 reference

## 1. 결정의 층
원시값은 색역/타입/간격 자산, 역할 토큰은 사용 의도, 컴포넌트 토큰은 지역 계약, 레이아웃 recipe는 조합의 문법을 담는다. 색상 하나가 주색으로 여러 역할을 맡을 수도 있고, 여러 주색이 서로 다른 브랜드/작업/상품 영역을 맡을 수도 있다. 하나의 primary/secondary 관계를 전 화면에 강요하지 않는다.
색 자산을 다대다 매칭한다: role → 허용 palette 후보 → theme/mode/density별 resolution → 실제 표면·foreground 쌍 검증. 예: {action,brand,chart,selected} 역할은 서로 다른 후보 색을 공유할 수 있지만 error/warning/success의 의미를 장식 팔레트와 혼용하지 않는다. 프로젝트가 주색 2~6개와 보조색 20여 개를 요구할 수 있으나 이를 일반 스킬의 고정 의무로 만들지 않는다.
토큰으로 만들 가치가 없는 독립 시각 자산/광학 보정은 예외 근거와 범위를 적는다. 같은 값이라도 역할이 다르면 추후 분리될 수 있고, 이름이 달라도 의미가 같다면 중복일 수 있다. 값의 동일성만으로 merge하지 않는다.

## 2. 컴포넌트 계약
Primitive(레이아웃·텍스트·입력 기본) / semantic component(특정 행동 의미) / composite(협조하는 상태) / recipe(제품 장면)로 나눈다. Atomic Design의 층위는 분류 도구이며 모든 프로젝트의 강제 폴더 구조가 아니다.
| 판단 | 유지/분리 기준 |
|---|---|
| variant | 동일 의미·상태 계약, 스타일/밀도 변경만 |
| slot/composition | 내용을 교체하되 읽기 순서와 상호작용 계약 유지 |
| 별도 컴포넌트 | 의미·키보드·데이터 소유·생명주기가 달라짐 |
| recipe | 공통 부품을 다른 목적으로 조립, 제품 문맥을 재현 |
'모든 기능을 하나의 거대 컴포넌트'와 '모든 조합마다 새 컴포넌트' 양쪽을 피한다. 조합 차원마다 유효 조합, 제외 이유, 디폴트, 예외, 확장 지점을 정의한다. 예: button.kind=action/destructive와 emphasis=high/low를 분리하고 destructive/high 사용처를 위험 행동으로 제한한다. 색·크기·반경을 전부 곱한 조합 수는 사용자 가치가 아니다.

## 3. 예측 가능한 조립
장면 intent → recipe → 영역/slot → semantic component → token 순으로 찾게 한다. 역으로 임의 조립을 요구받으면 부품 관계의 불변식(라벨/입력, 헤더/내용, 표/열 정렬, 선택 상태)을 먼저 제공한다.
동일 시스템으로 관제 표·상품 탐색·에디토리얼 랜딩을 구성하는 synthetic 비교: 관제는 행 밀도와 긴 숫자, 상품은 반복 타일과 이미지 비율, 랜딩은 서사·비대칭·표면의 긴장. 공통 토큰으로 연결하되 세 장면을 같은 카드 배열로 만들면 표현력이 부족하다. 예시뿐 아니라 선택 이유와 반례를 제공한다.
컴포넌트에 키보드·focus·의미·disabled를 내장해도 조합 단계에서 label 관계, 읽기 순서, 색 대비, 포커스 복귀가 깨질 수 있다. 접근성을 자동 보장한다고 선언하지 않는다.

## 4. 명세와 원전
DTCG Format 2025.10 https://www.designtokens.org/tr/2025.10/format/ 및 Resolver https://www.designtokens.org/tr/2025.10/resolver/ (2025-10-28 Final Community Group Report, 확인 2026-12-30): 도구 간 형식 및 복수 문맥 해석을 구분한다. W3C Recommendation은 아니다. 제품에서 실제 지원하는 parser/변환기의 버전을 확인하며 지원하지 않는 resolver 기능을 작동한다고 가정하지 않는다. 토큰 레이어나 디자인 철학 자체가 DTCG에서 의무라는 뜻은 아니다.
Carbon Data table https://www.carbondesignsystem.com/building-blocks/core/components/data-table/guidelines (확인 2026-12-30): 선택/확장/정렬 등 작업 목적에 따른 조합 예시. 시각 동일성이 아니라 각 변형의 행동 계약을 읽는다.
WCAG 2.2 https://www.w3.org/TR/WCAG22/ (확인 2026-12-30): 실제 조립 결과의 상호작용·대비·reflow 검증 기준.

## 5. 시스템 평가
서로 다른 3개 scene을 새 조립자가 문서만 보고 구현하게 하며 소요 시간, 선택 오류, 임의 override, 깨진 상태/접근성, 시각 문법 차이를 기록한다. theme switch 시 의미 유지/미정의 alias/순환/필수 쌍 대비를 검사하고 밀도 변경 시 실제 콘텐츠 길이로 테스트한다. 렌더/사용자가 없다면 문법 감사만 PASS로 보고 조립 편의·시각 품질은 NOT_RUN. 같은 화면에서 컴포넌트 수가 줄었다는 사실만으로 시스템 개선이라 판단하지 않는다.
