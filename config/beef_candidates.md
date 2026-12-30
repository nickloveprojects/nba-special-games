# Beef candidates (run 2026-12-30)

Games scanned: NBA 2026-12-30 (DET-NOP, WAS-TOR, CHI-BOS, PHI-PHX, NYK-UTA, GSW-HOU) and NFL 2026-12-31 (BAL at CIN). No NBA/NFL data files exist yet for later dates.
Nothing here has been added to rivalries.yaml or rivalries_nfl.yaml. Reply yes/no per item.

## 1. Devin Booker vs Joel Embiid — PHX vs PHI, 2026-12-30 (9:00 PM ET)
- Kind: Altercation
- Reason (per article): Booker and Embiid were each given double technical fouls after a heated exchange at the end of the first half of the Suns-76ers game on Feb. 7, 2026, which Philadelphia won 109-103; Booker said he told Embiid he was "too good of a player to be flopping like that."
- Source: Arizona Sports, published Feb. 8, 2026 (updated Feb. 9): https://arizonasports.com/nba/phoenix-suns/devin-booker-joel-embiid

```yaml
  - players: ["Devin Booker", "Joel Embiid"]
    kind: Altercation
    date: "2026-02-07"
    reason: "Booker and Embiid each received double technical fouls after exchanging words at the end of the first half of the 76ers' 109-103 win over the Suns on Feb. 7, 2026."
    sources:
      - {label: "Arizona Sports", url: "https://arizonasports.com/nba/phoenix-suns/devin-booker-joel-embiid"}
```

## 2. Dillon Brooks vs Joel Embiid — PHX vs PHI, 2026-12-30 (9:00 PM ET)
- Kind: Feud
- Reason (per article): After the Feb. 7, 2026 Suns-76ers game, Brooks criticized Embiid for flopping and said the refs did a good job for Philadelphia.
- Source: Arizona Sports, published Feb. 8, 2026: https://arizonasports.com/nba/phoenix-suns/devin-booker-joel-embiid
- Weaker, undated supporting source (EssentiallySports; page shows no publication date): reports Brooks called Embiid "a punk" at the free-throw line in the same game. Only the Arizona Sports claim is used in the reason below.

```yaml
  - players: ["Dillon Brooks", "Joel Embiid"]
    kind: Feud
    date: "2026-02-07"
    reason: "After the 76ers' 109-103 win over the Suns on Feb. 7, 2026, Brooks criticized Embiid for flopping and said the refs did a good job for Philadelphia."
    sources:
      - {label: "Arizona Sports", url: "https://arizonasports.com/nba/phoenix-suns/devin-booker-joel-embiid"}
```

## Claims I could not verify (not listed as candidates)
- Dre'Mont Jones (Ravens) shoving Joe Burrow on Dec. 14, 2025 (Fox News confirms the incident), but I could not confirm Jones is on the Ravens' current roster or in this game, and the pair is not in the game data. Left out.
- Search results for Draymond Green / Tari Eason / Kevin Durant / Dillon Brooks (Warriors-Rockets-Suns drama) were headlines only. I did not fetch them, and the players named are not on opposing teams in a game in this window (Green appears on WAS in the data). Left out.
- Embiid/Brooks "leaked audio" article has no publication date, so it is not used as a source.
- Nothing documented and confirmed for DET-NOP, WAS-TOR, CHI-BOS, NYK-UTA or GSW-HOU. Search hits there were older incidents involving other players (e.g. Pistons-Hornets brawl Feb. 2026, Celtics-Bulls officiating disputes).
