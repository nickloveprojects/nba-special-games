# Beef candidates — run of 2026-12-10

Games checked: NBA Dec 10 (13 games) and Dec 11 (SAS @ BOS); NFL Dec 10 (MIN @ NE). Pairs already in config/rivalries.yaml / rivalries_nfl.yaml were skipped. Rosters checked against ESPN's roster API on 2026-12-10.

## 1. Joel Embiid vs. Tolu Smith — DET @ PHI, Dec 10, 2026

- **Kind:** Altercation
- **Reason (per articles):** Embiid and Smith got into a shoving match in the second quarter of a 76ers-Pistons game in Detroit on Nov. 4, 2026; Embiid got the only technical foul after officials ruled he started it.
- **Sources (both fetched and confirmed):**
  - Larry Brown Sports, Nov. 4, 2026: https://larrybrownsports.com/basketball/joel-embiid-technical-foul-pistons-tolu-smith/777164
  - ClutchPoints, Nov. 5, 2026: https://clutchpoints.com/nba/detroit-pistons/pistons-fans-chant-f-embiid-after-technical-foul-on-tolu-smith
- **Notes:** No ejection and no punches were reported. ClutchPoints' headline mentions a technical on Smith, but its article text and Larry Brown Sports both say only Embiid got one. Both players are on the current ESPN rosters (Embiid, PHI; Smith, DET).

```yaml
  - players: ["Joel Embiid", "Tolu Smith"]
    kind: Altercation
    date: "2026-11-04"
    reason: "Embiid and Smith got into a shoving match in a 76ers-Pistons game on Nov. 4, 2026; officials ruled Embiid started it and gave him the only technical foul."
    sources:
      - {label: "Larry Brown Sports", url: "https://larrybrownsports.com/basketball/joel-embiid-technical-foul-pistons-tolu-smith/777164"}
      - {label: "ClutchPoints", url: "https://clutchpoints.com/nba/detroit-pistons/pistons-fans-chant-f-embiid-after-technical-foul-on-tolu-smith"}
```

## Otherwise: No new candidates

## Looked at and rejected / could not verify
- Grayson Allen vs. Chet Holmgren / Jalen Williams (Heavy, Dec. 10, 2025): Allen was ejected with a flagrant 2 for shoving Holmgren. But Allen is not on the current Suns roster, so the pair can't meet in OKC @ PHX. Dillon Brooks (PHX) also reacted, according to the article, but there was no specific act between him and a Thunder player. Not used.
- Draymond Green ejected for shoving Collin Gillespie (Nov. 2026): Gillespie plays for Phoenix, not Denver, so this doesn't apply to DEN @ GSW.
- Jeremiah Fears / Lu Dort, Jose Alvarado / Mark Williams, Naz Reid / Mouhamed Gueye: none of these pairs meet in the games checked.
- Jaylen Brown (now PHI) / Jayson Tatum: already listed. Brown / Duncan Robinson: already listed.
- Draymond Green / Nikola Jokic (2022 taunt): this was proposed in the Dec. 9 run as weak. It is not repeated here.
- No credible two-player items came up for: NYK-CHA, CHI-ORL, IND-WAS, NOP-BKN, CLE-MIA, TOR-MIL, POR-DAL, UTA-LAL, MIN-SAC, HOU-LAC, SAS-BOS, MIN-NE (NFL). I ran one standard search per game, so coverage is not exhaustive.
- Out of window (not checked this run): NFL games Dec 13–14.
