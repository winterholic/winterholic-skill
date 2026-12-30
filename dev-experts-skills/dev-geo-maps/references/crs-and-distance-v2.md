# 지도: 좌표와 거리의 의미
IETF [RFC 7946 GeoJSON](https://www.rfc-editor.org/rfc/rfc7946.html) 검색 발췌 확인: WGS84 경도/위도 단위와 좌표 순서. GeoJSON position은 [longitude,latitude]이며 UI SDK의 lat/lng 객체와 구별.
## 계약
CRS/단위/축 순서·좌표 정확도/출처를 명시. EPSG:4326의 axis convention과 라이브러리 always_xy 설정 차이. Web Mercator는 표시 편의의 투영이며 고위도 면적/거리 왜곡; 미터 거리·면적은 지오데식 또는 목적에 맞는 투영. 직선 거리와 실제 보행/도로 경로·ETA는 다른 값. antimeridian, 극지, 경계 bbox와 좌표 유효성.
## 제품
geocoding의 ambiguity/precision, 결과 후보·사용자 확인, 위치 권한·보존 최소화. map marker clustering과 viewport query·pagination, 좌표 캐시/지도 tile 정책 및 공급자 이용 조건. 네트워크 오류 시 대체 목록 및 접근성.
## 검증
합성 좌표의 실제 CRS forward/inverse transform 및 명시적 xy 순서를 확인. 거리 대조는 미실행. 실제 공급자 API·경로/요금·한국 국가 좌표계 통합·실사용 UX는 미검증.
