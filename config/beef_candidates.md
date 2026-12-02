# Beef candidates (run 2026-12-02)

Games checked: NBA 2026-12-02 and 2026-12-03 (NFL had no games in the 2-day window). Pairs already in config/rivalries*.yaml were skipped.
Nothing here has been added to config/rivalries.yaml. Say yes/no per item.

## 1. Naz Reid vs. Bennedict Mathurin — MIN @ LAC, 2026-12-02 (10:30 PM ET)
- Kind: Altercation
- Reason (checkable): Reid and Mathurin wrestled over the game ball after the Clippers' win over the Timberwolves in March 2026, which set off a midcourt scrum.
- Sources: SI (Mar 12, 2026) and New York Post via AOL (Mar 12, 2026). Heavy (Mar 12, 2026) quotes Mathurin: "Trying to get the game ball."
- Caveats: the articles disagree on the venue (SI says Minnesota, news.az says Intuit Dome) and on the score (152-128 vs 153-128). The reason avoids both. The NY Post piece only names Mathurin. SI and news.az name both players. Not confirmed from ESPN rosters (fetch was blocked), so please check that both are still on MIN/LAC.

```yaml
  - players: ["Naz Reid", "Bennedict Mathurin"]
    kind: Altercation
    date: "2026-03"
    reason: "Reid and Mathurin wrestled over the game ball after the Clippers beat the Timberwolves in March 2026, setting off a midcourt scrum."
    sources:
      - {label: "Sports Illustrated", url: "https://www.si.com/nba/kawhi-leonard-caps-off-stellar-game-vs-timberwolves-hilarious-reaction-postgame-fight"}
      - {label: "News.az", url: "https://news.az/news/scuffle-erupts-after-clippers-defeat-timberwolves-video"}
```

## 2. Luka Doncic vs. Jeremiah Fears — LAL @ NOP, 2026-12-02 (8:00 PM ET)
- Kind: Altercation
- Reason (checkable): Doncic and Fears went nose to nose in the third quarter of the Lakers' 133-121 win on Nov. 30, 2025, and each got a technical foul. Nobody was ejected.
- Sources: NBA official.nba.com altercation archive (dated Nov 30, 2025) confirms a double technical for Doncic and "Fears" at 4:46 of the 3rd. EssentiallySports supplies the full names and the nose-to-nose detail (lower-tier outlet, no date shown on the page).
- Caveats: the NBA page gives only the surname "Fears". The first name comes from EssentiallySports. The AP recap (ABC7, Dec 1, 2025) does not mention the incident. Roster membership today is unverified.

```yaml
  - players: ["Luka Doncic", "Jeremiah Fears"]
    kind: Altercation
    date: "2025-11-30"
    reason: "Doncic and Fears went nose to nose in the third quarter of a Lakers-Pelicans game on Nov. 30, 2025; both were given technical fouls."
    sources:
      - {label: "NBA.com (official archive)", url: "https://official.nba.com/archive/player-altercation-pelicans-lakers-2"}
      - {label: "EssentiallySports", url: "https://www.essentiallysports.com/nba-active-basketball-news-what-happened-between-luka-doncic-and-jeremiah-fears-hostile-act-leads-to-double-tech-in-lakers-pelicans"}
```

## Not listed / could not verify
- Hornets @ Celtics: Grant Williams ran over Jayson Tatum (flagrant 2, ejected) on Nov 1, 2024 (Fox Sports, CBS). That is old and a foul, not a documented feud. Jaylen Brown's "for-sure intentional" comment is only in CBS's summary. Skipped.
- Jazz @ Blazers, Spurs/Raptors, Magic/Mavericks, Heat/Wizards, Bulls/Cavaliers, Pacers/Hawks, Grizzlies/Pistons, Kings/Suns, Nuggets/76ers: searches surfaced only older team-level incidents or pairs already in the config. No new two-player item was confirmed.
- Kris Dunn vs. Jaden McDaniels technicals (Clippers-Wolves, EssentiallySports headline only): article not fetched, so not confirmed.
