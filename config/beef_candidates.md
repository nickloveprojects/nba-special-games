# Beef candidates (run 2026-12-04)

Games checked: NBA 2026-12-04 (PHI@ATL, SAS@DAL) and 2026-12-05 (BOS@DET, MEM@POR); NFL Sunday 2026-12-06 (12 games). Monday's DAL@SEA (12-07) is outside the 2-day window.
Nothing here has been added to config/rivalries*.yaml. Say yes/no.

## 1. Kayvon Thibodeaux vs. Kyle Juszczyk: SF @ NYG, 2026-12-06 (1:00 PM ET)
- Kind: Backstory (pregame comments from Thibodeaux only; I found no reply from Juszczyk to him)
- Reason (checkable): Before the Dec. 6 game, Thibodeaux said Juszczyk "put a target on his back" by speaking publicly about trash talk he heard from a Seahawks player.
- Sources: ESPN (Dec 3, 2026); Giants Wire via Yahoo (Dec 4, 2026).
- Goes in config/rivalries_nfl.yaml if approved.
- Note: Juszczyk is a fullback and has no entry in the 12-06 data. The config says cards are shown for QB/RB/WR/TE/K, so this may not display.

```yaml
  - players: ["Kayvon Thibodeaux", "Kyle Juszczyk"]
    kind: Backstory
    date: "2026-12-03"
    reason: "Before their Dec. 6, 2026 game, Thibodeaux said Juszczyk \"put a target on his back\" by speaking publicly about trash talk he heard from a Seahawks player."
    sources:
      - {label: "ESPN", url: "https://www.espn.com/nfl/story/_/id/50675017/giants-thibodeaux-juszczyk-broke-code-airing-trash-talk"}
      - {label: "Giants Wire via Yahoo", url: "https://sports.yahoo.com/nfl/articles/giants-thibodeaux-calls-kyle-juszczyk-115536069.html"}
```

## No new NBA candidates

## Checked and rejected
- Jeffery Simmons / Sam Cosmi (WSH@TEN): they were in a 2024 scuffle (Fox News), but Simmons was traded to the Bears in Oct 2026 (search headlines from NFL.com and NBC Sports).
- C.J. Gardner-Johnson / Efton Chism III (BUF@NE): jab on Oct 4, 2026 (Boston.com), but the Bills reportedly cut Gardner-Johnson in early November.
- Dyson Daniels / Trendon Watford (PHI@ATL): March 2026 confrontation (Roundtable), but Watford signed with the Pelicans (Hoops Rumors headline).
- Ja Morant vs. Grizzlies (MEM@POR): he said he has no hard feelings (Bleacher Report, Oct 28); no Grizzlies player named.
- Jaylen Waddle vs. Dolphins (MIA@DEN): the article fetched had no player quotes about each other.

## Could not verify
- Rhamondre Stevenson / Matt Milano scuffle, 2025 (BUF@NE): I could not confirm Milano's current team, and did not fetch the incident articles.
- SF Chronicle piece on other Giants players' replies to Juszczyk: page could not be fetched.
- Names are spelled as in the articles; ESPN rosters were not checked directly.
- Searches were not exhaustive, especially for the smaller NFL matchups.
