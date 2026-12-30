# nextjs upstream — 로컬 스냅샷 감사

기준 커밋 94966c3bbab4ebbd3b9b8f01ffb24f59c94faca4. 원본 디렉터리는 수정하지 않는다. wrapper blob `07fae3076ccbd64f443f80ff8c85887abc7523b6`, upstream SKILL blob `437896b40cc30d87f617661c4f12ba424d303fe4`, upstream tree `289b0b728a81f5ceb8471c2d66a951e4db18886f`.

- 정규화한 본문 동일: true. wrapper 146줄, upstream 146줄. 서로에게 없는 고유 행 0/0 (순서와 중복을 무시한 보조 통계이며 semantic diff가 아님).
- 원본 tree 파일 21개를 기록. 로컬 next-best-practices SKILL blob과 동일 여부: true. 동일 blob이라도 설치 경로·활성화가 동일함을 뜻하지 않는다.
- 원격 upstream repository/revision 및 라이선스 전문, 실제 설치 매핑, 최신성과 실행은 미검증. 공식 프레임워크 문서는 upstream 자체의 출처/라이선스 증거가 아니다.
- [로컬 snapshot ledger](../../../../evidence/deep-imported-20261230/upstream-snapshot.json). 갱신 시 외부 원전의 pinned revision과 라이선스를 확보하고 snapshot 전체를 비교. 원본 직접 개작 금지. 현재 상태는 로컬 snapshot 감사만 완료.
