# Beef candidates (run of 2026-12-06)

Games checked: NBA 2026-12-06 (7 games), NFL 2026-12-06 (12 games) and 2026-12-07 (DAL @ SEA).
Nothing here has been added to config/rivalries.yaml or config/rivalries_nfl.yaml.

## 1. Kevin Durant (HOU) vs Dillon Brooks (PHX)
- **Game:** Suns at Rockets, 2026-12-06, 3:30 PM ET (both on current ESPN rosters)
- **Kind:** Altercation
- **Reason:** Durant and Brooks got into a face-to-face confrontation in the fourth quarter of the Suns-Rockets game on Nov. 25, 2026; both were given technical fouls and Brooks, who already had one, was ejected.
- **Sources:**
  - Arizona Sports, Nov. 26, 2026: https://arizonasports.com/nba/phoenix-suns/dillon-brooks-kevin-durant-face-to-face
  - Yardbarker (Houston Rockets OnSI), Nov. 26, 2026: https://www.yardbarker.com/nba/articles/kevin_durant_discusses_heated_confrontation_with_dillon_brooks/s1_17031_44622882

```yaml
  - players: ["Kevin Durant", "Dillon Brooks"]
    kind: Altercation
    date: "2026-11-25"
    reason: "Durant and Brooks had a face-to-face confrontation in the fourth quarter of a Suns-Rockets game on Nov. 25, 2026; both received technical fouls and Brooks was ejected on his second."
    sources:
      - {label: "Arizona Sports", url: "https://arizonasports.com/nba/phoenix-suns/dillon-brooks-kevin-durant-face-to-face"}
      - {label: "Yardbarker", url: "https://www.yardbarker.com/nba/articles/kevin_durant_discusses_heated_confrontation_with_dillon_brooks/s1_17031_44622882"}
```

## 2. Kris Dunn (LAC) vs Jaden McDaniels (MIN)
- **Game:** Clippers at Timberwolves, 2026-12-06, 7:00 PM ET (both on current ESPN rosters)
- **Kind:** Altercation
- **Reason:** In the Feb. 26, 2026 Timberwolves-Clippers game, McDaniels was called for a Flagrant 1 and Dunn was assessed a technical foul after the play.
- **Sources:**
  - NBA Official (Player Altercation report), Feb. 26, 2026: https://official.nba.com/archive/player-altercation-timberwolves-clippers/
  - EssentiallySports (describes Dunn shoving McDaniels, McDaniels pushing back; single secondary source): https://www.essentiallysports.com/nba-active-basketball-news-what-happened-between-jaden-mcdaniels-and-kris-dunn-technicals-fly-as-minnesota-timberwolves-los-angeles-clippers-heats-up

```yaml
  - players: ["Jaden McDaniels", "Kris Dunn"]
    kind: Altercation
    date: "2026-02-26"
    reason: "In a Feb. 26, 2026 Timberwolves-Clippers game, McDaniels was called for a Flagrant 1 and Kris Dunn was assessed a technical foul on the play, per the NBA's official altercation report."
    sources:
      - {label: "NBA Official", url: "https://official.nba.com/archive/player-altercation-timberwolves-clippers/"}
      - {label: "EssentiallySports", url: "https://www.essentiallysports.com/nba-active-basketball-news-what-happened-between-jaden-mcdaniels-and-kris-dunn-technicals-fly-as-minnesota-timberwolves-los-angeles-clippers-heats-up"}
```

## NFL
No new candidates. Searches did not surface a dated, named-outlet item naming two players for any of these games that I could confirm.

## Claims I could not verify
- Durant vs Brooks, April 7, 2026 (Phoenix): SI and Fadeaway World describe heated words and a Durant move that dropped Brooks. They rely on fan video and "reportedly" lip-reading, so I left them out of the reason.
- Durant vs Brooks: earlier social-media exchange with Suns owner Mat Ishbia that references Brooks' March DUI arrest. Not confirmed here; left out.
- Dunn vs McDaniels: the Star Tribune recap could not be fetched (robots blocked). The shove detail rests on EssentiallySports alone.
- Naz Reid shoving Brandon Miller (EssentiallySports headline, Dec. 4, 2026): body not available, and Reid is not on the Clippers or Timberwolves in the pairs checked. Not listed.
- Amen Thompson vs Jalen Green (April 2026): Green is not on the current Suns roster.
- NBA games not yielding a confirmable new pair: MIL @ UTA, ORL @ CLE, WAS @ NYK, LAL @ OKC, SAC @ DEN.
