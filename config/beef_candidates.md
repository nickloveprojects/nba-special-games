# Beef candidates (auto-generated 2026-12-15)

Window: 2 NBA games on Tue Dec 15, 13 NBA games on Wed Dec 16, and 1 NFL game (Chargers-49ers) on Thu Dec 17.
Nothing here is added to config/rivalries.yaml or config/rivalries_nfl.yaml; paste only what you approve.
2 new candidates (items 1-2), both for Wed Dec 16. Items from the Dec 14 run (Thompson/Alvarado, Portis/Powell, Curry/Stewart, Doncic/Fears) were for Dec 14 games and are dropped.
Each team assignment below comes from data/nba.sqlite (last seen Oct 30 - Nov 1, 2026), not a live ESPN roster check, because the ESPN roster pages could not be fetched this run. Please confirm both players are active before pasting.

## 1. Scotty Pippen Jr. vs Myron Gardner (NBA)
- Game: Heat at Grizzlies, Wed 2026-12-16, 8:00 PM ET (FedExForum)
- Kind: Altercation
- Reason (per sources): In a Grizzlies-Heat game on Feb. 21, 2026, Gardner bumped Pippen from behind, Pippen shoved Gardner, both got technical fouls and were ejected, and the NBA fined each $35,000.
- Sources:
  - NBA Communications, Feb 23, 2026: https://pr.nba.com/scotty-pippen-jr-myron-gardner-fined/
  - Fox Sports, updated Feb 23, 2026: https://www.foxsports.com/articles/nba/nba-fines-scotty-pippen-jr-and-myron-gardner-35000-each-for-scuffle-at-grizzliesheat-game
- Note: the Fox Sports page says only "Saturday night"; the Feb. 21 date comes from the NBA page. A larger scrum spilled into the stands per Fox Sports, but this reason covers only the two players.

```yaml
  - players: ["Scotty Pippen Jr.", "Myron Gardner"]
    kind: Altercation
    date: "2026-02-21"
    reason: "Gardner bumped Pippen from behind and Pippen shoved him in a Grizzlies-Heat game on Feb. 21, 2026. Both were ejected and the NBA fined each $35,000."
    sources:
      - {label: "NBA Communications", url: "https://pr.nba.com/scotty-pippen-jr-myron-gardner-fined/"}
      - {label: "Fox Sports", url: "https://www.foxsports.com/articles/nba/nba-fines-scotty-pippen-jr-and-myron-gardner-35000-each-for-scuffle-at-grizzliesheat-game"}
```

## 2. Anthony Edwards vs Jarred Vanderbilt (NBA)
- Game: Lakers at Timberwolves, Wed 2026-12-16, 9:30 PM ET (Target Center)
- Kind: Altercation (minor; shoves)
- Reason (per source): At the end of the first quarter of a Timberwolves-Lakers game on Feb. 27, 2025, Vanderbilt bumped Edwards, Edwards shoved him, Vanderbilt shoved back, and both got technical fouls.
- Source: Larry Brown Sports, Feb 27, 2025: https://larrybrownsports.com/basketball/anthony-edwards-shoving-match-lakers-player-jarred-vanderbilt/684086
- Note: 22 months old, single source, no ejections or suspensions.

```yaml
  - players: ["Anthony Edwards", "Jarred Vanderbilt"]
    kind: Altercation
    date: "2025-02-27"
    reason: "They shoved each other at the end of the first quarter of a Timberwolves-Lakers game on Feb. 27, 2025, and both got technical fouls."
    sources:
      - {label: "Larry Brown Sports", url: "https://larrybrownsports.com/basketball/anthony-edwards-shoving-match-lakers-player-jarred-vanderbilt/684086"}
```

## Looked at and rejected
- Draymond Green and Tyrese Haliburton (Warriors-Pacers, Dec 16): Yardbarker (May 23, 2025) shows Green defending Haliburton's choke pose on his podcast; no beef between them. https://www.yardbarker.com/nba/articles/draymond_green_prays_to_god_adam_silver_and_the_nba_do_not_go_after_tyrese_haliburtons_wealth_after_choke_pose/s1_17667_42236771
- Nuggets-Trail Blazers (Dec 15): the only search hits were the 2019 playoff scuffle and a 2020 Seth Curry/Barton scuffle; I did not check whether anyone involved is still on either roster, and no current-player beef turned up.
- Jose Alvarado vs Pelicans (Knicks at Pelicans, Dec 16): coverage of his return is friendly; no named Pelicans player in any dispute.
- Chargers-49ers (Thu Dec 17): the only 49ers beef found involves Seahawks and Rams players, not the Chargers.
- Spurs-Cavaliers, Spurs-Raptors, Cavaliers-Magic, Kings-Thunder: searches returned only old or unrelated incidents (e.g. 2023 Draymond Green/Sabonis stomp, which is Warriors-Kings, not this game).
- Pistons-Suns: Jalen Duren and Miles Bridges are already in config/rivalries.yaml.

## Claims I could not verify
- Current teams for Pippen Jr., Gardner, Vanderbilt and Edwards rest on the repo's data/nba.sqlite (last updated Oct 30 - Nov 1, 2026), not a live roster.
- I ran one or two broad searches for most games rather than a search per matchup, so quiet games are not proof that no beef exists.
- Only the articles fetched for items 1-2 and the Yardbarker piece were opened; nothing else in the search results was used.

## Still unapplied
- The Herro-Adebayo and Antetokounmpo-Herro entries on the beef-approved branch are not in main's config/rivalries.yaml.
