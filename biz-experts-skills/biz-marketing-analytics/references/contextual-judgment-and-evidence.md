# 기여와 증분성
last-click/MTA는 관측 접점에 대한 분배 규칙이며 실제 반사실을 직접 보여주지 않는다. MMM은 시간별 집계/가정과 충분한 변동에 의존. randomized holdout/geo test는 배정·오염·표본·시차·동일 기간의 조건 확인. [Google Conversion Lift 측정 설명](https://support.google.com/google-ads/answer/14102450?hl=en)은 treatment/control의 전환 비교를 설명한다.
## 계산
불균등 표본에서는 전환수의 직접 차가 아니라 분모를 고려한 rate 차이를 해당 모집단에 적용. 예: 1000명 중 60 vs 500명 중 25, 6% vs 5%, 1%p 차이. 동일 조건 가정에서 treatment 규모로 환산한 증분 10건; 표본 오차 및 실제 무작위 배정 검증 필요. iCPA는 증분 전환이 0/음수/불확실하면 해석 주의.
## 과제
가상 2채널의 높은 attributed ROAS와 낮은 lift, 반대의 사례. 순이익·환불·중복·관측 누락 및 실험 비용과 결정을 비교. 점 추정만으로 확정적 인과 결론 금지.
