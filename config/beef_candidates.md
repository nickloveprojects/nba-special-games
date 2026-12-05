# Beef candidates (run 2026-12-05)

Games checked: NBA 2026-12-05 (BOS@DET, MEM@POR); NFL 2026-12-06 (12 games) and 2026-12-07 (DAL@SEA). web/data has no NBA slate for 12-06 or 12-07, so no NBA games on those days were checked.
Nothing here has been added to config/rivalries*.yaml. Say yes/no.

**No new candidates.** The one below was also listed on 12-04 and is not in the config yet.

## 1. Kayvon Thibodeaux vs. Kyle Juszczyk: SF @ NYG, 2026-12-06 (1:00 PM ET)
- Kind: Backstory (comments from Thibodeaux only; I found no reply from Juszczyk to him)
- Reason (checkable): Before the Dec. 6, 2026 game, Thibodeaux said Juszczyk "put a target on his back" by talking publicly about what gets to him with trash talk.
- Sources: [amNewYork, Dec 3, 2026](https://www.amny.com/sports/giants-kayvon-thibodeaux-juszczyk-12-3-26/); [NBC Sports, Dec 3, 2026](https://www.nbcsports.com/nfl/profootballtalk/rumor-mill/news/kayvon-thibodeaux-kyle-juszczyk-put-on-a-target-on-his-back-with-recent-complaints) (both fetched this run)
- Goes in config/rivalries_nfl.yaml if approved.
- Note: Juszczyk is a fullback, and the config says cards are shown for QB/RB/WR/TE/K, so check that this will display.

```yaml
  - players: ["Kayvon Thibodeaux", "Kyle Juszczyk"]
    kind: Backstory
    date: "2026-12-03"
    reason: "Before their Dec. 6, 2026 game, Thibodeaux said Juszczyk \"put a target on his back\" by talking publicly about what gets to him with trash talk."
    sources:
      - {label: "amNewYork", url: "https://www.amny.com/sports/giants-kayvon-thibodeaux-juszczyk-12-3-26/"}
      - {label: "NBC Sports", url: "https://www.nbcsports.com/nfl/profootballtalk/rumor-mill/news/kayvon-thibodeaux-kyle-juszczyk-put-on-a-target-on-his-back-with-recent-complaints"}
```

## Checked and not listed
- Rhamondre Stevenson / Matt Milano (BUF@NE): [ClutchPoints, Dec 15, 2025](https://clutchpoints.com/nfl/patriots-news-rhamondre-stevenson-calls-scuffle-matt-milano-dumb-decision) confirms a brief scuffle, but I could not confirm Milano is on a 2026 roster.
- C.J. Gardner-Johnson / Efton Chism III (BUF@NE): Oct. 2026 jab confirmed ([WFMD](https://www.wfmd.com/2026/10/05/the-bills-and-patriots-are-talking-trash-about-each-other-and-the-verbal-joust-is-very-entertaining/)); the 12-04 run found Gardner-Johnson was reportedly cut by the Bills (not rechecked).
- Jeffery Simmons / Sam Cosmi (WSH@TEN): 2024 scuffle ([Fox News, Dec 1, 2024](https://www.foxnews.com/sports/commanders-titans-players-get-heated-kerfuffle-amid-early-domination)); the 12-04 run found Simmons was traded to the Bears (not rechecked).
- Cameron Jordan / Tristan Wirfs: Jan. 2026 exchange ([SI](https://www.si.com/nfl/buccaneers/onsi/news/buccaneers-tristan-wirfs-saints-cam-jordan-trade-blows-over-podcast-comments-2026)), but the Saints and Buccaneers do not play each other in this window.
- Ja Morant vs. Grizzlies (MEM@POR): search headlines say he holds no grudge; no Grizzlies player named in anything confirmed.

## Limits of this run
- Searches were not exhaustive; several NFL matchups got only a shared two-game search.
- Names are spelled as in the articles; ESPN rosters were not checked directly.
