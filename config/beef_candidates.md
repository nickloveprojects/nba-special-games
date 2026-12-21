# Beef candidates (run: 2026-12-21)

Games checked: NBA Mon Dec 21 (10 games) and NFL Mon Dec 21 (Patriots at Chiefs). web/data had no Dec 22 slate at run time.
Nothing here has been added to config/rivalries.yaml or config/rivalries_nfl.yaml. Reply yes/no per item.

## 1. Bobby Portis (MIA) vs Norman Powell (CHI) - proposed before, no decision recorded in config
- Game: Bulls at Heat, Mon 2026-12-21, 7:30 PM ET (NBA)
- Kind: Feud
- Reason: In August 2026, after Powell suggested Miami had to take Portis to get Giannis Antetokounmpo, Portis told him on X to "keep my name out your mouth."
- Sources: [Bleacher Report, Aug. 11, 2026](https://bleacherreport.com/articles/25470151-heats-bobby-portis-calls-out-norman-powell-giannis-trade-remark-keep-my-name-out-your-mouth), [Larry Brown Sports, Aug. 10, 2026](https://larrybrownsports.com/basketball/bobby-portis-fires-back-norman-powell/765413)
- Context (not part of the reason): Powell replied "You my dawg brotha always supporting" and invited Portis to talk directly ([Hoops Wire via Yardbarker, Aug. 11, 2026](https://www.yardbarker.com/nba/articles/norman_powell_explains_heat_comments_after_bobby_portis_fires_back/s1_17038_44163794)). Hot Hot Hoops (Dec. 21) calls tonight Powell's first game back in Miami. SI says he is available on a minutes limit.

```yaml
  - players: ["Bobby Portis", "Norman Powell"]
    kind: Feud
    date: "2026-08"
    reason: "In August 2026, after Powell suggested Miami had to take Portis to get Giannis Antetokounmpo, Portis told him on X to \"keep my name out your mouth.\""
    sources:
      - {label: "Bleacher Report", url: "https://bleacherreport.com/articles/25470151-heats-bobby-portis-calls-out-norman-powell-giannis-trade-remark-keep-my-name-out-your-mouth"}
      - {label: "Larry Brown Sports", url: "https://larrybrownsports.com/basketball/bobby-portis-fires-back-norman-powell/765413"}
```

## 2. Jaylen Brown (PHI) vs Grayson Allen (CHA) - new, minor
- Game: 76ers at Hornets, Mon 2026-12-21, 7:00 PM ET (NBA)
- Kind: Altercation
- Reason: Both got technical fouls after tangling over a loose ball, with teammates joining in, in a 76ers-Hornets game on Oct. 31, 2026.
- Sources: [ClutchPoints, Oct. 31, 2026](https://clutchpoints.com/nba/nba-stories/nba-news-jaylen-brown-grayson-allen-mix-up-76ers-hornets)
- Caveat: one source, and a single in-game incident with no follow-up found.

```yaml
  - players: ["Jaylen Brown", "Grayson Allen"]
    kind: Altercation
    date: "2026-10-31"
    reason: "Both got technical fouls after tangling over a loose ball, with teammates joining in, in a 76ers-Hornets game on Oct. 31, 2026."
    sources:
      - {label: "ClutchPoints", url: "https://clutchpoints.com/nba/nba-stories/nba-news-jaylen-brown-grayson-allen-mix-up-76ers-hornets"}
```

## 3. Devin Booker (PHX) vs Jaden McDaniels (MIN) - proposed before, no decision recorded in config
- Game: Suns at Timberwolves, Mon 2026-12-21, 8:00 PM ET (NBA)
- Kind: Altercation (older than 12 months)
- Reason: McDaniels was ejected for making contact with Booker after they argued late in a Timberwolves-Suns game on Jan. 29, 2025; Booker got a technical.
- Sources: [Larry Brown Sports, Jan. 29, 2025](https://larrybrownsports.com/basketball/jaden-mcdaniels-ejected-incident-devin-booker/646108), [NBA Official](https://official.nba.com/archive/player-altercation-timberwolves-suns-3), [FOX 9, Jan. 30, 2025](https://www.fox9.com/sports/chris-finch-jaden-mcdaniels-ejected-timberwolves-win-suns)

```yaml
  - players: ["Devin Booker", "Jaden McDaniels"]
    kind: Altercation
    date: "2025-01-29"
    reason: "McDaniels was ejected for making contact with Booker after they argued late in a Timberwolves-Suns game on Jan. 29, 2025; Booker got a technical."
    sources:
      - {label: "Larry Brown Sports", url: "https://larrybrownsports.com/basketball/jaden-mcdaniels-ejected-incident-devin-booker/646108"}
      - {label: "NBA Official", url: "https://official.nba.com/archive/player-altercation-timberwolves-suns-3"}
```

## Dropped for tonight
- Anthony Edwards vs Dillon Brooks (proposed Dec. 20): both are listed out for tonight with knee injuries ([Squawka, Dec. 21](https://www.squawka.com/ca/news/nba/suns-vs-timberwolves-prediction-team-news/)). Suns had not filed their official report when that page was written.

## Claims not verified / leads dropped
- Brown vs Allen: neither was seen on an injury report, but neither was positively confirmed to play tonight.
- Booker's status tonight was not separately confirmed.
- Isaiah Stewart jawed at the Pelicans bench after a Nov. 2026 Grizzlies loss ([ClutchPoints, Nov. 3](https://clutchpoints.com/nba/memphis-grizzlies/grizzlies-news-isaiah-stewart-reveals-real-reason-for-pelicans-scuffle-after-memphis-ot-loss)): no Pelicans player named, so no pair.
- Aaron Gordon vs his former team (DEN at LAC): trade coverage surfaced no dispute with a Nuggets player in the headlines; articles not opened.
- No usable two-player item turned up in search for Knicks-Cavaliers, Kings-Magic, Trail Blazers-Nets, Bucks-Spurs, Pacers-Lakers, Nuggets-Clippers, Grizzlies-Pelicans (Grant-Missi is already in config) or Patriots-Chiefs. Searches were a sample, not one per player pairing.

## Housekeeping
- The Herro-Adebayo and Antetokounmpo-Herro entries on the beef-approved branch are still not in main's config/rivalries.yaml.
