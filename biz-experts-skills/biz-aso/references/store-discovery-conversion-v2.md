# 스토어 방문에서 실제 가치까지
2026-12-31 · 판단 지식
Apple Product Page Optimization https://developer.apple.com/app-store/product-page-optimization/ 및 Google Play listing experiments https://support.google.com/googleplay/android-developer/answer/12053285 (공식 검색 발췌): 지원되는 소재를 테스트하고 기존 페이지와 비교. 적용 가능한 metadata·대상·실험 정책은 실제 콘솔/현재 문서 확인.
## 진단
노출/페이지 방문/첫 다운로드·설치/첫 실행/활성의 서로 다른 단위와 기간. 검색 결과에서 직접 설치되는 등 store 정의에 따라 funnel이 완전한 중첩이 아닐 수 있다. 동일 source·locale·기기·정의에 한해 비교. 검색 의도·카테고리·리뷰·앱 실제 품질과 스크린샷 약속을 연결. 검색량과 설치 가능성은 다르다.
## 소재 실험
아이콘은 작은 크기 식별, 첫 화면은 실제 가치/상황, 뒤의 화면은 증거/사용 방법/제약. 국가별 직역이 아니라 실제 사용자 언어·화면 길이·문화·지원 범위 확인. 가상의 앱에서 A=결과 먼저, B=사용 과정 먼저. 실제 화면에서만 지원 기능을 제시하고 없는 기능·평점·수상·개인정보 주장 금지.
## 합성 전환
동일 정의의 방문자 A 1000/설치 120=12%, B 500/설치 75=15%, 상대 +25%와 절대 +3%p. 표본/무작위화/통계 불확실성 및 제품 버전/광고 mix 확인 전 B 승리 단정 금지. 설치 후 첫 가치·삭제/리뷰 악화도 guardrail. 실제 콘솔 정책·소재/설치 결과 검증 없음.

## v3: 실험의 적용 범위와 소재의 역할
Apple PPO의 공식 안내는 iOS/iPadOS 15+ 대상 무작위 treatment, 동일 방문자의 treatment 유지, icon·screenshot·preview의 비교를 설명한다. 40%를 두 treatment에 균등 배정하면 각각 20%, 원본 60%다. 한 번에 최대 90일 테스트, 신규 소재 review, alternate icon binary 포함 조건은 현재 페이지 기준이며 실제 console 조건 확인. metadata 전체/키워드 실험을 자동 지원한다고 가정하지 않는다. Google Play listing experiments는 게시 앱의 그래픽/텍스트 변형 및 install/open 기반 결과를 비교하며 language와 locale eligibility, experiment audience 설정을 확인. 두 플랫폼의 정의·평가 방법·유효 대상은 다르다. 국가·언어·트래픽 source·버전·디바이스 구성과 동일 시점의 실험을 비교. 신규 설치와 재다운로드, store impression과 product page view, 첫 실행 및 actual activation을 분리한다. 예시 A 120/1000, B 75/500은 12% vs 15%, +3pp/+25% 상대 변화이나 배정과 분모·불확실성 없이 결론 불가. 실제 화면에 없는 기능, 제3자 리뷰·개인정보 보장·구독 비용을 잘못 표현하지 않는다. 아이콘의 소형 식별성과 첫 스크린샷의 약속, 이후 proof·제약·지역별 언어를 함께 설계. 소재를 여러 개 동시에 바꾼 경우 어떤 요소의 효과인지 식별 불가. 설치를 늘려도 구독취소/삭제·불만이 증가하면 실제 가치는 악화 가능.
출처: https://developer.apple.com/app-store/product-page-optimization/ 관련 본문 직접 확인, https://support.google.com/googleplay/android-developer/answer/12053285 검색 발췌(2027-01-02). 실제 콘솔·스토어 게시·설치 실험 없음.
