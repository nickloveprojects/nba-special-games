# Beef candidates (run: 2026-12-31)

Games scanned: NBA Dec 31 (9 games); NFL Dec 31 BAL@CIN, Jan 2 WSH@JAX and KC@LAC.
Nothing here is in config/rivalries*.yaml. Awaiting your yes/no.

## 1. Karl-Anthony Towns vs Dillon Brooks
- Game: Knicks at Suns, Dec 31, 2026, 9:00 PM ET (Phoenix)
- Kind: Altercation
- Reason: Towns was called for his fourth foul after hitting Brooks in the face with his right hand; the two exchanged words and scuffled until officials separated them in a Knicks-Suns game on Jan. 17, 2026 (Suns won 106-99).
- Sources: Sports Illustrated Knicks On SI, Jan. 18, 2026, by Jayesh Pagar. Roster check: Brooks signed a 3-year extension with Phoenix (AP via Fox Sports, Aug. 5, 2026).

```yaml
  - players: ["Karl-Anthony Towns", "Dillon Brooks"]
    kind: Altercation
    date: "2026-01-17"
    reason: "Towns was called for a foul after hitting Brooks in the face, and the two exchanged words and scuffled until officials separated them in a Knicks-Suns game on Jan. 17, 2026."
    sources:
      - {label: "Sports Illustrated", url: "https://www.si.com/nba/knicks/onsi/news/new-york-knicks-karl-anthony-towns-gets-into-heated-exchange-against-phoenix-suns-dillon-brooks"}
```

## 2. Luka Doncic vs Jeremiah Fears
- Game: Lakers at Pelicans, Dec 31, 2026, 8:00 PM ET (New Orleans)
- Kind: Altercation
- Reason: Both were given technical fouls in the third quarter (4:46) of the Lakers' 133-121 win over the Pelicans on Nov. 30, 2025, after a confrontation; no one was ejected.
- Sources: CBS Sports play-by-play (double technical, confirmed); EssentiallySports (describes nose-to-nose confrontation and the "hostile act" review, undated page).
- Caveat: the two sources differ on how it started (EssentiallySports: Fears blocked Doncic with an arm in his face; SSBCrack: a hard foul). The reason below uses only the double technical plus the confrontation. I did not confirm Fears is on New Orleans' current roster beyond the matchup; please check.

```yaml
  - players: ["Luka Doncic", "Jeremiah Fears"]
    kind: Altercation
    date: "2025-11-30"
    reason: "Doncic and Fears were both assessed technical fouls after a confrontation in the third quarter of the Lakers' 133-121 win over the Pelicans on Nov. 30, 2025."
    sources:
      - {label: "CBS Sports", url: "https://www.cbssports.com/nba/gametracker/recap/NBA_20251130_NO@LAL"}
      - {label: "EssentiallySports", url: "https://www.essentiallysports.com/nba-active-basketball-news-what-happened-between-luka-doncic-and-jeremiah-fears-hostile-act-leads-to-double-tech-in-lakers-pelicans"}
```

## Not verified / dropped
- Teair Tart slapping Travis Kelce (Chargers-Chiefs, Sep. 2025, SI Sept. 9, 2025): confirmed, but Kelce's 2026 status is unclear (coverage suggests his Chiefs tenure ended) and he is not in the KC data. Not proposed.
- Ravens-Bengals (Burrow/Ravens defenders, Chase/Ramsey): search snippets only, articles not fetched, no clear two-player pair for tonight's game.
- Commanders-Jaguars, Chiefs-Chargers (other), Spurs-Hornets, Bucks-Hawks, Clippers-Cavs, Magic-Pacers, Nets-Kings, Heat-Thunder: no confirmed two-player item between players on these teams. Nuggets-Wolves (Jokic/McDaniels, Jokic/Randle) already listed.
