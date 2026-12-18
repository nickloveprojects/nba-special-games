# Beef candidates — run of 2026-12-18

Window: NBA games Dec 18-19, NFL games Dec 19-20 (no NBA file for Dec 20 existed). Nothing here has been added to config/rivalries*.yaml; approve and paste.

## 1. Amik Robertson vs. Justin Jefferson (NFL)
- Game: Lions at Vikings, 2026-12-20 (1:00 PM ET window per web/data/nfl/2026-12-20.json: DET@MIN)
- Kind: Feud
- Reason: During a Nov. 2, 2025 Lions-Vikings game, FOX cameras caught Robertson trash-talking Jefferson after a Lions sack; Robertson later told fans on X he stopped Jefferson on a crucial third down, that Jefferson's touchdown was much earlier, and that he'd see him again.
- Sources: Sports Illustrated, Nov. 3, 2025 (fetched, confirmed): https://www.si.com/nfl/vikings/onsi/news/lions-cornerback-fires-back-at-fans-after-justin-jefferson-trash-talk
  EssentiallySports (fetched, no publication date shown; used only as corroboration): https://www.essentiallysports.com/nfl-active-news-vikings-lions-star-amik-robertson-sets-record-straight-on-heated-exchange-with-justin-jefferson-after-loss-to-vikings

```yaml
  - players: ["Amik Robertson", "Justin Jefferson"]
    kind: Feud
    date: "2025-11-02"
    reason: "Robertson was caught on camera trash-talking Jefferson during a Nov. 2, 2025 Lions-Vikings game, then told fans on X he stopped Jefferson on a crucial third down and would see him again."
    sources:
      - {label: "Sports Illustrated", url: "https://www.si.com/nfl/vikings/onsi/news/lions-cornerback-fires-back-at-fans-after-justin-jefferson-trash-talk"}
```

## 2. Cam Johnson vs. Austin Reaves (NBA) — weak, one-off incident
- Game: Lakers at Nuggets, 2026-12-19 (LAL@DEN, 9:00 PM ET)
- Kind: Altercation
- Reason: ClutchPoints (Oct. 17, 2026) reports Johnson was ejected on a Flagrant 2 for elbowing Reaves in the face in a Nuggets-Lakers game on a Friday (article implies Oct. 16, 2026).
- Source: ClutchPoints, Oct. 17, 2026 (fetched, confirmed): https://clutchpoints.com/nba/denver-nuggets/nuggets-cam-johnson-ejected-from-lakers-clash-after-elbowing-austin-reaves
- Judgment call: single flagrant foul, no reported feud or comments. Include only if you want incident-level entries.

```yaml
  - players: ["Cam Johnson", "Austin Reaves"]
    kind: Altercation
    date: "2026-10"
    reason: "Johnson was ejected on a Flagrant 2 for elbowing Reaves in the face in a Nuggets-Lakers game in October 2026."
    sources:
      - {label: "ClutchPoints", url: "https://clutchpoints.com/nba/denver-nuggets/nuggets-cam-johnson-ejected-from-lakers-clash-after-elbowing-austin-reaves"}
```

## Could not verify / not used
- Exact game date of the Johnson-Reaves incident: the article says "Friday" and is dated Oct. 17, 2026; the Oct. 16 date is inferred, so the YAML uses "2026-10".
- Current team rosters and ESPN spellings for all four players were not checked against ESPN this run (no entries for them in the day files). Confirm before pasting.
- Search results naming only one player or only teams (e.g. Durant-Brooks Rockets/Suns, Diggs-Alexander-Nixon Texans/Packers, Chase-Ramsey Bengals/Steelers, Jokic-Dort, Jokic-McDaniels) were skipped: none involve a pair in this window's games, or were not fetched.
- Coverage was partial: searches were grouped, not one per game. Games with no targeted search: OKC@CHA, GSW@TOR, UTA@BOS, SAC@NOP, CHI@SAS, POR@CHA, ORL@ATL, CHI@DAL; NFL IND@TEN, CLE@NYG, NO@TB, ATL@WSH, CIN@CAR, NYJ@ARI, DEN@LV, SEA@PHI, CHI@BUF, MIA@GB, JAX@HOU, DAL@LAR. Already listed pairs were not repeated.
