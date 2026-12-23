# Beef candidates, run of 2026-12-23

Window: games on 2026-12-23 (NBA, 15 games), 2026-12-24 (NFL HOU-PHI) and 2026-12-25 (NFL BUF-DEN, GB-CHI, LAR-SEA).
Each item below was confirmed by fetching the article. Nothing here has been added to the rivalry configs.
Names use ESPN spellings as best I could tell; I could not check today's rosters or injury status, so confirm both players are active before approving.

## 1. Jeremiah Fears vs Luguentz Dort (NBA)
- **Game:** Pelicans at Thunder, 2026-12-23, 8:00 PM ET
- **Kind:** Altercation
- **Reason:** Dort shoved Fears as time expired in the Thunder's 104-95 win on Jan. 27, 2026, a postgame scrum followed, and the NBA fined each $25,000 with no suspensions.
- **Sources:**
  - Sports Illustrated, Jan. 28, 2026: https://www.si.com/nba/lu-dort-jeremiah-fears-get-into-postgame-altercation-after-thunder-win-over-pelicans
  - theScore: https://thescore.com/nba/news/3466993
- Not confirmed from the articles I fetched: the "soft" remark. A search result headline says Fears called Dort "soft", but I did not fetch that article, so it is left out of the reason.

```yaml
  - players: ["Jeremiah Fears", "Luguentz Dort"]
    kind: Altercation
    date: "2026-01-27"
    reason: "Dort shoved Fears as time expired in the Thunder's 104-95 win over the Pelicans on Jan. 27, 2026, and a postgame scrum followed. The NBA fined each player $25,000 and did not suspend either."
    sources:
      - {label: "Sports Illustrated", url: "https://www.si.com/nba/lu-dort-jeremiah-fears-get-into-postgame-altercation-after-thunder-win-over-pelicans"}
      - {label: "theScore", url: "https://thescore.com/nba/news/3466993"}
```

## 2. Luther Burden III vs Keisean Nixon (NFL)
- **Game:** Packers at Bears, 2026-12-25
- **Kind:** Altercation
- **Reason:** In the Packers' 28-21 win over the Bears in December 2025, Burden put his hand on Nixon's chest and neck area and the NFL fined him $11,075 for unnecessary roughness.
- **Sources:**
  - Sports Illustrated (Bears On SI), Dec. 13, 2025: https://www.si.com/nfl/bears/onsi/nfl-hits-bears-receiver-with-fine-for-incident-against-packers
  - Sports Illustrated (Bears On SI), Jan. 13, 2026, on a separate pregame scuffle before the Jan. 10, 2026 Wild Card game where Burden and Nixon are both mentioned: https://www.si.com/nfl/bears/onsi/news/why-luther-burden-iii-was-ready-to-squabble-up-with-the-packers
- Not confirmed: the SI article gives the game date only through an embedded Dec. 7, 2025 tweet, so the date below is "2025-12". The Jan. 2026 article names Nixon as the only Packer in the scuffle and does not say Burden and Nixon fought each other then.

```yaml
  - players: ["Luther Burden III", "Keisean Nixon"]
    kind: Altercation
    date: "2025-12"
    reason: "In the Packers' 28-21 win over the Bears in December 2025, Burden put his hand on Nixon's chest and neck area after Nixon jawed at him, and the NFL fined Burden $11,075 for unnecessary roughness."
    sources:
      - {label: "Sports Illustrated (Bears On SI)", url: "https://www.si.com/nfl/bears/onsi/nfl-hits-bears-receiver-with-fine-for-incident-against-packers"}
```

## 3. Zaire Franklin vs Luther Burden III (NFL)
- **Game:** Packers at Bears, 2026-12-25
- **Kind:** Feud
- **Reason:** After the Packers beat the Bears 31-7 on Oct. 11, 2026, Franklin said Burden "quit today" after Burden had said the Bears wanted to "make them quit", and Burden answered a post about Franklin's comments with a laughing emoji and a baseball cap emoji.
- **Source:** Chicago Sun-Times, Oct. 11, 2026: https://chicago.suntimes.com/bears/2026/10/11/bears-packers-zaire-franklin-luther-burden-quit-final-score-31-7-nfl
- Not confirmed: the fetch tool paraphrased Franklin, so only the short phrase "He quit today" (tool's quote: "He quit today, by the day. He didn't want to play any more.") should be treated as his words. I read the emoji reply as a dismissal; the article only describes the emojis, so the YAML reason does not interpret them.

```yaml
  - players: ["Zaire Franklin", "Luther Burden III"]
    kind: Feud
    date: "2026-10-11"
    reason: "After the Packers beat the Bears 31-7 on Oct. 11, 2026, Franklin said Burden \"quit\" in the game, responding to Burden saying the Bears wanted to make Green Bay quit. Burden replied to a social-media post about Franklin's comments with a laughing emoji and a baseball-cap emoji."
    sources:
      - {label: "Chicago Sun-Times", url: "https://chicago.suntimes.com/bears/2026/10/11/bears-packers-zaire-franklin-luther-burden-quit-final-score-31-7-nfl"}
```

## 4. Puka Nacua vs Julian Love (NFL)
- **Game:** Rams at Seahawks, 2026-12-25
- **Kind:** Feud
- **Reason:** On Logan Paul's "Impaulsive" podcast Nacua said of Love, "We're not friends. He took a couple shots at me mid-game", and Love replied that Nacua is "my rival."
- **Source:** ClutchPoints, Aug. 18, 2026: https://clutchpoints.com/nfl/seattle-seahawks/seahawks-news-julian-love-responds-puka-nacua-offseason-seattle-hate
- Not confirmed: which game Love's "shots" came from, and the podcast's air date (the article is dated Aug. 18, 2026). Verify Love is still a Seahawk before approving.

```yaml
  - players: ["Puka Nacua", "Julian Love"]
    kind: Feud
    date: "2026-08-18"
    reason: "Nacua said on the \"Impaulsive\" podcast that he and Love are \"not friends\" and that Love \"took a couple shots at me mid-game\"; Love responded that Nacua is \"my rival\" (reported Aug. 18, 2026)."
    sources:
      - {label: "ClutchPoints", url: "https://clutchpoints.com/nfl/seattle-seahawks/seahawks-news-julian-love-responds-puka-nacua-offseason-seattle-hate"}
```

## Looked at but not listed
- Cam Johnson / Austin Reaves (Nuggets at Lakers, 2026-12-23): Johnson was ejected after a Flagrant 2 elbow to Reaves in a preseason game on Oct. 16, 2026 (ClutchPoints, Oct. 17, 2026). A single flagrant foul with no stated feud, so I held it back. Tell me if you want it as an Altercation.
- Jared Verse / Seahawks (NFL.com): Verse said he has "a disdain in my heart" for the Seahawks but names no player, and the page has no date.
- Grant Williams / Jalen Suggs (Sportskeeda): the article has no stated date, and I could not confirm the teams today.
- CJ Gardner-Johnson / Jalen Hurts (SI, June 16, 2025): the article calls it an implied jab and quotes no statement about Hurts.
- Search results for Warriors-Clippers, Bulls-Heat, Hawks-Pistons, Bucks-Timberwolves, Grizzlies-Raptors, Pacers-Suns, Kings-Mavericks, Spurs-Nets, Cavaliers-Wizards, Bills-Broncos, Knicks-Jazz and Rockets-76ers turned up no pair of players on those teams with a confirmed, dated story. Many hits were league-wide fights involving other teams. I did not fetch articles for these.

## Claims I could not verify
- Current rosters and availability for all eight players above.
- The "soft" remark by Fears about Dort (headline only).
- Exact date of the first Burden-Nixon incident (Dec. 7, 2025 inferred from an embedded tweet).
