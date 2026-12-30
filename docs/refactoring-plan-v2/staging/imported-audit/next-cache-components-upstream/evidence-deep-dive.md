# next-cache-components upstream — 로컬 스냅샷 감사

기준 커밋 94966c3bbab4ebbd3b9b8f01ffb24f59c94faca4. 원본 디렉터리는 수정하지 않는다. wrapper blob `26e5ae3c8884387bc5e4c9410edf332cf84a39c2`, upstream SKILL blob `13a8961d94881f9d92323f51f11be4731dd475d9`, upstream tree `a6f29564b9228af553737bd437c7016fc3dc44e0`.

- 정규화한 본문 동일: true. wrapper 406줄, upstream 406줄. 서로에게 없는 고유 행 0/0 (순서와 중복을 무시한 보조 통계이며 semantic diff가 아님).
- 원본 tree 파일 1개를 기록. 로컬 래퍼의 cache API 관련 검증 메타데이터는 공식 설치 버전의 지원 여부와 대조해야 한다.
- 원격 upstream repository/revision 및 라이선스 전문, 실제 설치 매핑, 최신성과 실행은 미검증. 공식 프레임워크 문서는 upstream 자체의 출처/라이선스 증거가 아니다.
- [로컬 snapshot ledger](../../../../evidence/deep-imported-20261230/upstream-snapshot.json). 갱신 시 외부 원전의 pinned revision과 라이선스를 확보하고 snapshot 전체를 비교. 원본 직접 개작 금지. 현재 상태는 로컬 snapshot 감사만 완료.
