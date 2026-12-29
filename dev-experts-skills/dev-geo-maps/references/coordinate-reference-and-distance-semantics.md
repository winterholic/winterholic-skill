# 좌표·공간 질의의 의미
위경도(degrees)와 투영 좌표(meters 등), datum/CRS, 축 순서, source API contract를 기록. 내부 명명된 lat/lon과 GeoJSON의 경도/위도 순서 같은 외부 형식은 경계에서 명시 변환. 범위 검증만으로 뒤바뀐 유효 좌표를 항상 탐지할 수 없다. 작은 영역의 평면 근사, 구면 거리, 지오데식, 실제 도로/도보 경로는 목적과 오차가 다르다.
## 데이터/표시
point/line/polygon, 경계 포함 여부, antimeridian, projection distortion, bounding box와 정확한 공간 질의. 줌/cluster/label overlap, 지도와 목록/접근성의 동등한 정보. geocoding은 정확도/불확실성·주소 버전, 위치 권한·최소 수집·보관과 사용 목적을 관리. 타인의 정밀 위치를 추적하는 기능으로 확대하지 않는다.
## 검증
합성 좌표의 변환/거리 대칭·0 거리·날짜변경선 근처, 실제 원천 CRS별 독립 known point. 실제 경로 ETA·지도 API 비용/제약은 공식 현재 정보 및 허가된 호출 없이는 확정하지 않는다.
