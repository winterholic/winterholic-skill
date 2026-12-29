# Source status correction — W5/W6

Original W5/W6 evidence overstated retrieval. Earlier READ_PARTIAL labels in individual new references must be interpreted using this correction; original implementation was synthesis, not retrieval. During W7 sub/imported pass (2026-12-29 KST), actual search-result excerpts inspected:

| Source | URL | Observed scope | Status |
|---|---|---|---|
| SEC Investor.gov | https://www.investor.gov/introduction-investing/investing-basics/how-stock-markets-work/types-orders | market/stop/limit price and execution constraints | READ_PARTIAL |
| SEC bulletin | https://www.investor.gov/introduction-investing/general-resources/news-alerts/alerts-bulletins/investor-bulletins-14 | execution price and broker-specific order conditions | READ_PARTIAL |
| French Data Library | https://mba.tuck.dartmouth.edu/pages/faculty/Ken.French/data_library.html | historical archives, CIZ methodology shift; exact factor construction detail pending | READ_PARTIAL |
| Damodaran | https://pages.stern.nyu.edu/~adamodar/New_Home_Page/valquestions/growth.htm | reinvestment/return, dilution | READ_PARTIAL |
| ALFRED | https://alfred.stlouisfed.org/help | vintage data and revisions | READ_PARTIAL |
| BIS | https://www.bis.org/media-releases/20160114-revised-framework-market-risk-capital-requirements-issued-basel-committee | 2016 bank capital framework, ES and liquidity horizon | READ_PARTIAL |
| USFA | https://www.usfa.fema.gov/gallery/pictographs/pictograph34.html | slide lid over small grease fire, turn burner off | READ_PARTIAL |
| CDC | https://www.cdc.gov/stroke/signs-symptoms/index.html | stroke warning signs, emergency action; US emergency number not applicable to Korea | READ_PARTIAL |
| NIST recovery implementation resource | https://pages.nist.gov/800-63-4-Implementation-Resources/account-recovery/index.html | recovery options/risk | READ_PARTIAL; normative standard still unreviewed |
| 국가법령정보센터 | https://www.law.go.kr/main.do | official portal, legal materials; specific statutes not reviewed | READ_PARTIAL |

No full-document review, no claim-level audit or acceptance. Individual dated claims must be checked before reliance; existing upstream provenance not verified merely by local blob IDs.
