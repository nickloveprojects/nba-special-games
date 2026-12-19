# Beef candidates (run: 2026-12-19)

Window: games on 2026-12-19 through 2026-12-21 (14 NBA, 15 NFL). Nothing here has been added to `config/rivalries.yaml` or `config/rivalries_nfl.yaml`. Each item below is a candidate for you to approve.

## NBA

### 1. Goga Bitadze (Magic) vs. Dyson Daniels (Hawks)
- **Game:** Magic at Hawks, Sat 2026-12-19, 7:00 PM ET
- **Kind:** Altercation
- **Reason (per articles):** Bitadze was ejected for a flagrant-2 foul on Hawks teammate Jock Landale in an April 1, 2026 Magic-Hawks game, and Daniels went after Bitadze and received a technical foul.
- **Sources:**
  - Bouncepass / basketball.com.au, published 2026-04-02: https://www.basketball.com.au/news/dyson-daniels-confronts-goga-bitadze-as-atlanta-hawks-beat-orlando-magic
  - SI (Magic On SI), published 2026-04-02: https://www.si.com/nba/magic/onsi/news/why-goga-bitadze-was-ejected-orlando-magic-vs-atlanta-hawks
  - SI (Magic On SI), published 2026-04-08, Quin Snyder called the play "dirty": https://www.si.com/nba/magic/onsi/news/hawks-coach-still-upset-at-this-dirty-play-from-this-magic-big-01knq2zvt36w
- **Notes:** The Bouncepass article does not mention a technical on Daniels; the SI article does, so the YAML says only what both support. The primary beef is Bitadze vs. Landale (Landale's ankle injury ended his season). I put Daniels in the pair because the card needs a player pair and Daniels is the one who confronted Bitadze. Landale is on the Hawks 2026-27 roster, so a Bitadze-Landale entry is also possible if he is active.

```yaml
  - players: ["Goga Bitadze", "Dyson Daniels"]
    kind: Altercation
    date: "2026-04-01"
    reason: "Bitadze was ejected for a flagrant-2 foul on Hawks teammate Jock Landale in an April 1, 2026 Magic-Hawks game, and Daniels went after Bitadze, who was separated from Daniels by players and coaches."
    sources:
      - {label: "Bouncepass", url: "https://www.basketball.com.au/news/dyson-daniels-confronts-goga-bitadze-as-atlanta-hawks-beat-orlando-magic"}
      - {label: "Sports Illustrated", url: "https://www.si.com/nba/magic/onsi/news/why-goga-bitadze-was-ejected-orlando-magic-vs-atlanta-hawks"}
```

### 2. Desmond Bane (Magic) vs. Onyeka Okongwu (Hawks)
- **Game:** Magic at Hawks, Sat 2026-12-19, 7:00 PM ET
- **Kind:** Altercation
- **Reason (per article):** Bane was ejected after a flagrant foul on Okongwu and spiking the ball at Okongwu's head, a technical foul; Bane said "I swiped at the ball, and it happened to hit him."
- **Source:** CBS Sports, Robby Kalland, published 2025-11-05: https://www.cbssports.com/nba/news/magic-desmond-bane-ejected-spikes-ball-on-hawks-onyeka-okongwu
- **Notes:** The article calls the game "Tuesday night" in one place and "Wednesday night" in another, so I dated the YAML `2025-11`. Only one outlet was confirmed; add a second source if you want one.

```yaml
  - players: ["Desmond Bane", "Onyeka Okongwu"]
    kind: Altercation
    date: "2025-11"
    reason: "Bane was ejected after a flagrant foul on Okongwu and a technical for spiking the ball into Okongwu's head as he went to the ground in a November 2025 Magic-Hawks game."
    sources:
      - {label: "CBS Sports", url: "https://www.cbssports.com/nba/news/magic-desmond-bane-ejected-spikes-ball-on-hawks-onyeka-okongwu"}
```

## NFL
No new candidates. Nothing found that named two specific players from a listed game and that I could confirm from a fetched article.

## Claims I could not verify (not listed above)
- **Luka Doncic (Lakers) vs. Peyton Watson (Nuggets) trash talk:** only found via Essentially Sports, Yardbarker and Sportskeeda ("leaked audio"); not confirmed in a primary outlet.
- **Giannis Antetokounmpo (Heat) vs. Trey Lyles (Kings), March 2023 scuffle:** well reported (NBC Sports, CBS Sports), but I did not fetch the articles or confirm that Lyles is on the Kings now.
- **Jaylen Brown vs. Isaiah Stewart (Dec 2025 double technicals):** confirmed by Boston.com, but Stewart is now on the Grizzlies, so it does not apply to Celtics-Pistons. Stewart already has an entry with Miles Bridges, who is on the Suns in tonight's Suns-Grizzlies game.
- **Ryan Rollins (Bucks) vs. P.J. Washington (Mavericks), December 2025, $25K fines each:** Washington's team is not in a game in this window.
- **Marlon Humphrey vs. Steelers linemen (Nov 2024):** the SI article does not describe a two-player feud.
- **Kings-Bucks / Warriors-Rockets / Thunder-Spurs incidents:** the players involved are not in this window's games, or I could not confirm the current rosters.
- **Current rosters:** ESPN roster pages were not fetchable in this run. I confirmed Hawks and Magic membership from SI and ESPN preview pages (the ESPN page does not mention Bitadze) and from the game data's entries.
