# Beef candidates — run of 2026-12-25

Games covered: NBA Dec 25-26, NFL Dec 25-27. Nothing here has been added to config/rivalries.yaml or config/rivalries_nfl.yaml. Reply yes/no per item.
Existing pairs were skipped. Facts below come from fetched articles, not search snippets.

## 1. Victor Wembanyama vs Jalen Brunson (NBA)
- Game: Spurs at Knicks, Dec 25, 2026, 12:00 PM ET
- Kind: Altercation
- Reason: In Game 3 of the 2026 NBA Finals (June 8, 2026), Wembanyama put a hand on the back of Brunson's head and shoved him to the floor with no foul called, and Brunson confronted him face to face.
- Sources: [Fox News, June 8, 2026](https://www.foxnews.com/sports/victor-wembanyama-puts-hand-jalen-brunsons-head-pushes-refs-look-way-game-3); [Bleacher Report, June 9, 2026](https://bleacherreport.com/articles/25435525-jalen-brunson-reacts-wemby-shoving-him-viral-video-knicks-loss-spurs-nba-finals-g3) (Brunson: "whatever you saw is what you saw")

```yaml
  - players: ["Victor Wembanyama", "Jalen Brunson"]
    kind: Altercation
    date: "2026-06-08"
    reason: "In Game 3 of the 2026 NBA Finals, Wembanyama put a hand on the back of Brunson's head and shoved him to the floor with no foul called; Brunson confronted him face to face."
    sources:
      - {label: "Fox News", url: "https://www.foxnews.com/sports/victor-wembanyama-puts-hand-jalen-brunsons-head-pushes-refs-look-way-game-3"}
      - {label: "Bleacher Report", url: "https://bleacherreport.com/articles/25435525-jalen-brunson-reacts-wemby-shoving-him-viral-video-knicks-loss-spurs-nba-finals-g3"}
```

## 2. Victor Wembanyama vs Karl-Anthony Towns (NBA)
- Game: Spurs at Knicks, Dec 25, 2026, 12:00 PM ET
- Kind: Altercation
- Reason: In Game 4 of the 2026 NBA Finals (June 10, 2026), Wembanyama's elbow hit Towns in the face and the NBA ruled it a flagrant 1.
- Source: [Bleacher Report, June 10, 2026](https://bleacherreport.com/articles/25437562-wemby-elbows-kat-video-during-knicks-vs-spurs-game-4-will-star-be-suspended-after-flagrant-1)
- Note: The article reports contact and a ruling only. It does not say the hit was intentional or that there was a confrontation. Weaker than #1.

```yaml
  - players: ["Victor Wembanyama", "Karl-Anthony Towns"]
    kind: Altercation
    date: "2026-06-10"
    reason: "In Game 4 of the 2026 NBA Finals, Wembanyama's elbow hit Towns in the face and the NBA ruled it a flagrant 1 foul."
    sources:
      - {label: "Bleacher Report", url: "https://bleacherreport.com/articles/25437562-wemby-elbows-kat-video-during-knicks-vs-spurs-game-4-will-star-be-suspended-after-flagrant-1"}
```

## 3. Luther Burden III vs Keisean Nixon (NFL)
- Game: Packers at Bears, Dec 25, 2026, 1:00 PM ET
- Kind: Altercation
- Reason: The NFL fined Burden $11,075 for unnecessary roughness after an on-field altercation with Nixon in a Bears-Packers game in December 2025; Nixon was not disciplined.
- Source: [Pro Football Network, Dec 14, 2025](https://www.profootballnetwork.com/luther-burden-iii-nfl-fine-choking-keisean-nixon/)
- Note: The article gives no exact game date (it says "last Sunday's divisional matchup"), so the date is entered as 2025-12. A second source (SI, Jan 2026) says Burden joined a pregame scuffle with Packers players on Jan 10, 2026, but names only Nixon among Packers players there. The search headline mentions "choking"; the fetched article text only says unnecessary roughness, so the YAML uses that.

```yaml
  - players: ["Luther Burden III", "Keisean Nixon"]
    kind: Altercation
    date: "2025-12"
    reason: "The NFL fined Burden $11,075 for unnecessary roughness after an on-field altercation with Nixon in a Bears-Packers game in December 2025; Nixon was not disciplined."
    sources:
      - {label: "Pro Football Network", url: "https://www.profootballnetwork.com/luther-burden-iii-nfl-fine-choking-keisean-nixon/"}
```

## 4. Luther Burden III vs Zaire Franklin (NFL)
- Game: Packers at Bears, Dec 25, 2026, 1:00 PM ET
- Kind: Feud
- Reason: After Packers 31, Bears 7 on Oct 11, 2026, Franklin said of Burden "He quit today, by the day," responding to Burden's earlier line about making the Packers "quit"; Burden replied on social media with emojis.
- Source: [Chicago Sun-Times, Oct 11, 2026](https://chicago.suntimes.com/bears/2026/10/11/bears-packers-zaire-franklin-luther-burden-quit-final-score-31-7-nfl)
- Check before adding: Franklin did not appear in the Dec 25 game data, which only lists some players, so confirm he is on the active Packers roster. His ESPN spelling is unconfirmed. Burden's "make them quit" quote was said on Monday, and the article reads his emoji reply as a denial.

```yaml
  - players: ["Luther Burden III", "Zaire Franklin"]
    kind: Feud
    date: "2026-10-11"
    reason: "After the Packers beat the Bears 31-7 on Oct. 11, 2026, Franklin said of Burden \"He quit today, by the day,\" answering Burden's earlier remark about making the Packers \"quit\"; Burden replied on social media with emojis."
    sources:
      - {label: "Chicago Sun-Times", url: "https://chicago.suntimes.com/bears/2026/10/11/bears-packers-zaire-franklin-luther-burden-quit-final-score-31-7-nfl"}
```

## Could not verify / left out
- Draymond Green vs Nikola Jokic (Warriors at Nuggets, Dec 25, 10:30 PM ET): Bleacher Report (Dec 19, 2026) has Green saying on a podcast that Jokic is "essentially holding the Denver Nuggets hostage". That is commentary with no response from Jokic, so I did not list it. Older Green-Jokic incidents turned up in search results (ejection, 2022 playoff altercation) but I did not fetch them.
- Puka Nacua vs Nick Emmanwori (Rams at Seahawks, Dec 25): the only article found (EssentiallySports) is undated, mixes up the teams, and has no quotes. Not verifiable.
- LeBron James vs Luka Doncic (76ers at Lakers): only preview and "message" pieces in search, none fetched. No documented beef.
- Heat-Celtics, Timberwolves-Thunder, and the Dec 26-27 NBA and NFL games: only search results, nothing fetched or confirmed as a two-player item. Coverage of Dec 26-27 games was shallow.
