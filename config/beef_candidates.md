# Beef candidates (run: 2026-12-20)

Games checked: NBA Dec 20-21 (20 games) and NFL Dec 20-21 (13 games). Nothing here has been added to config/rivalries.yaml or config/rivalries_nfl.yaml. Reply yes/no per item.

## 1. Anthony Edwards (MIN) vs Dillon Brooks (PHX)
- Game: Suns at Timberwolves, Mon 2026-12-21, 8:00 PM ET (NBA)
- Kind: Altercation
- Reason: Edwards said Brooks hit him in the face during a Feb. 6, 2025 Wolves-Rockets game; the two got tangled up and exchanged words and were separated, and Edwards said afterward "He plays dirty."
- Sources: Star Tribune (Feb. 7, 2025), Sports Illustrated (Feb. 7, 2025), theScore (Feb. 2025, no dateline; the game date was inferred from the Star Tribune dateline)
- Note: Brooks was on the Rockets then; both are on their current teams per web/data/2026-12-21.json.

```yaml
  - players: ["Anthony Edwards", "Dillon Brooks"]
    kind: Altercation
    date: "2025-02-06"
    reason: "Edwards said Brooks hit him in the face during a Feb. 6, 2025 Wolves-Rockets game; they got tangled up and exchanged words and were separated, and Edwards said afterward \"He plays dirty.\""
    sources:
      - {label: "Star Tribune", url: "https://www.startribune.com/minnesota-timberwolves-houston-rockets-anthony-edwards-chris-finch/601218422"}
      - {label: "Sports Illustrated", url: "https://www.si.com/nba/anthony-edwards-scored-41-told-everyone-dillon-brooks-dirty-play"}
      - {label: "theScore", url: "https://www.thescore.com/nba/news/3211879/edwards-rips-rockets-brooks-after-tussle-he-plays-dirty"}
```

## 2. Justin Jefferson (MIN) vs Amik Robertson (DET)
- Game: Lions at Vikings, Sun 2026-12-20, 8:20 PM ET (NFL)
- Kind: Feud
- Reason: In the Vikings' 27-24 win over the Lions on Nov. 2, 2025, Robertson was caught on FOX cameras barking at Jefferson after a third-down stop, and answered Vikings fans on X saying he did it after he "strapped him on a crucial 3rd down stop."
- Sources: Minnesota Vikings On SI / Sports Illustrated (Nov. 3, 2025); EssentiallySports (undated)
- Note: Jefferson is a WR so the NFL card would show. See unverified list: Robertson's current Lions roster status not confirmed.

```yaml
  - players: ["Justin Jefferson", "Amik Robertson"]
    kind: Feud
    date: "2025-11-02"
    reason: "In the Vikings' 27-24 win over the Lions on Nov. 2, 2025, Lions CB Robertson was caught on FOX cameras barking at Jefferson after a third-down stop, then told Vikings fans on X he did it after he \"strapped him on a crucial 3rd down stop.\""
    sources:
      - {label: "Sports Illustrated", url: "https://www.si.com/nfl/vikings/onsi/news/lions-cornerback-fires-back-at-fans-after-justin-jefferson-trash-talk"}
```

## 3. Baker Mayfield (TB) vs Demario Davis (NO)
- Game: Saints at Buccaneers, Sun 2026-12-20, 1:00 PM ET (NFL)
- Kind: Rivalry
- Reason: Before their Week 8 2025 game, Mayfield said of the Saints "It has not exactly been clean play from their part when we play them," and Davis responded "the game is played between the white lines."
- Sources: Bucs Gameday / Sports Illustrated (Oct. 24, 2025)
- Caveat (weak): Mayfield's comment was about the Saints as a team, not Davis by name; Davis said he did not have the context of what Mayfield said. Include only if you are fine with that. Mayfield is a QB so the NFL card would show.

```yaml
  - players: ["Baker Mayfield", "Demario Davis"]
    kind: Rivalry
    date: "2025-10-24"
    reason: "Ahead of their Week 8 2025 game, Mayfield said of the Saints, \"It has not exactly been clean play from their part when we play them,\" and Saints LB Davis responded, \"the game is played between the white lines.\""
    sources:
      - {label: "Sports Illustrated", url: "https://www.si.com/nfl/buccaneers/onsi/news/saints-fire-back-after-baker-mayfield-trash-talk-ahead-of-buccaneers-matchup-demario-davis"}
```

## 4. Tristan Wirfs (TB) vs Cameron Jordan (NO)
- Game: Saints at Buccaneers, Sun 2026-12-20, 1:00 PM ET (NFL)
- Kind: Feud
- Reason: On Jordan Schultz's podcast, Jordan called Wirfs "fat as hell" (Jan. 2026); Wirfs replied on X with an AI image captioned "Rent free," and Jordan answered that Wirfs was "rent free" in his head.
- Sources: BucsGameday / Sports Illustrated (Jan. 18, 2026)
- Caveat: Both are offensive/defensive linemen, so the NFL board card (QB/RB/WR/TE/K only) would NOT display this pair. Listed for completeness. Config spelling: ESPN lists "Cameron Jordan".

```yaml
  - players: ["Tristan Wirfs", "Cameron Jordan"]
    kind: Feud
    date: "2026-01"
    reason: "On a podcast, Saints DE Jordan called Bucs OT Wirfs \"fat as hell\"; Wirfs replied on X with an AI image captioned \"Rent free,\" and Jordan answered that Wirfs was \"rent free\" in his head (January 2026)."
    sources:
      - {label: "Sports Illustrated", url: "https://www.si.com/nfl/buccaneers/onsi/news/buccaneers-tristan-wirfs-saints-cam-jordan-trade-blows-over-podcast-comments-2026"}
```

## Claims not verified / leads dropped
- Current rosters for Robertson, Cameron Jordan, Davis and Jefferson could not be confirmed (ESPN roster pages were blocked). Check before approving 2-4.
- Edwards-Brooks: theScore page has no dateline; date taken from Star Tribune (Feb. 7, 2025). An EssentiallySports claim of "leaked audio" from Edwards to Brooks was not fetched and is NOT used.
- Marlon Humphrey vs Steelers linemen Broderick Jones/Zach Frazier (SI, Dec. 7, 2024, BAL at PIT): confirmed, but neither Steeler is a skill player so no card would show.
- Tyler Herro (MIL) vs Bam Adebayo (MIA), reported altercation July 10, 2026 (SI, July 11, 2026): confirmed, but MIL and MIA are not playing each other in this window.
- Already in config (skipped): Bridges-Stewart, Mike Evans-Lattimore, Jerami Grant-Missi, Champagnie-Mitchell/Williams, Embiid-Towns.
- Searched with no usable two-player item: Wizards-Nets, Rockets-Raptors, Jazz-Cavaliers, Kings-Heat, Thunder-Hawks (Dort now on ATL after a July 2026 trade; no beef found), Spurs-Pelicans, Pistons-Celtics, Warriors-Bucks, Pacers-Clippers/Lakers, Nuggets-Clippers, Knicks-Cavaliers (Hart-Mitchell chain taunt was March 2024, outside window), Magic-Kings, Blazers-Nets, Dolphins-Packers, Colts-Titans, Browns-Giants, Falcons-Commanders, Bengals-Panthers, Jaguars-Texans, Jets-Cardinals, Broncos-Raiders, Cowboys-Rams, Patriots-Chiefs. The Bulls-Heat (Norman Powell) and Dort-Thunder reunions are backstory only, no named beef.
