from app import streaks

REC = [
    {"id": "o", "stat": "dd", "scope": "opening", "holder": "Bill Walton", "n": 34, "years": "1976-77",
     "label": "NBA record for a streak to open a season", "source": {"label": "NBA.com", "url": "https://x/a"}},
    {"id": "t", "stat": "dd", "scope": "opening", "team": "NYK", "holder": "Walt Bellamy", "n": 13, "years": "",
     "label": "old Knicks record for a streak to open a season", "source": {"label": "RM", "url": "https://x/b"}},
    {"id": "w", "stat": "dd", "scope": "any", "holder": "Wilt Chamberlain", "n": 227, "years": "1964-67",
     "label": "NBA record for consecutive double-doubles", "source": {"label": "NBA.com", "url": "https://x/c"}},
]


def g(date, pts, reb, ast=0, result="W", playoff=False):
    return {"date": date, "pts": pts, "reb": reb, "ast": ast, "result": result, "playoff": playoff}


def log(n_dd, extra=()):
    games = [g(f"2026-12-{27 - i:02d}", 20, 11) for i in range(n_dd)]
    return games + list(extra)


def test_streak_counts_from_newest_and_flags_opening():
    info = streaks.analyze(log(30))
    assert info["n"] == 30 and info["opening"]


def test_streak_broken_earlier_is_not_opening():
    info = streaks.analyze(log(12, [g("2026-11-01", 8, 7)]))
    assert info["n"] == 12 and not info["opening"]


def test_unfinished_game_and_playoffs_ignored():
    games = [g("2026-12-28", 2, 2, result=""), g("2026-12-27", 20, 11)] + [g("2026-04-30", 1, 1, playoff=True)]
    assert streaks.analyze(games)["n"] == 1


def test_double_double_can_come_from_assists():
    assert streaks.is_dd(g("d", 20, 3, 10)) and not streaks.is_dd(g("d", 20, 9, 9))


def test_tag_needs_n_to_tie_and_pass_record():
    t = streaks.tags_for("Karl-Anthony Towns", streaks.analyze(log(30)), REC, "NYK")[0]
    assert t["kind"] == "streak" and t["needed"] == 4
    assert "30 straight double-doubles to open the season" in t["headline"]
    assert "Needs 4 more to tie the NBA record for a streak to open a season (34, Bill Walton, 1976-77); 5 to pass it." in t["headline"]
    assert "already past the old Knicks record" in t["detail"]
    assert {s["url"] for s in t["sources"]} >= {"https://x/a", "https://x/b"}


def test_opening_record_not_used_when_streak_did_not_start_the_season():
    info = streaks.analyze(log(30, [g("2026-10-01", 5, 5)]))
    assert info["opening"] is False
    t = streaks.tags_for("X", info, REC, "BOS")
    assert t and "34" not in t[0]["headline"]


def test_short_streak_or_far_from_records_is_quiet():
    assert streaks.tags_for("X", streaks.analyze(log(9)), REC, "BOS") == []
    assert streaks.tags_for("X", streaks.analyze(log(12, [g("2026-11-01", 1, 1)])), REC, "BOS") == []


def test_tie_wording_at_record():
    t = streaks.tags_for("X", streaks.analyze(log(34)), REC, "BOS")[0]
    assert "ties the NBA record" in t["headline"] and "one more passes it" in t["headline"]


def test_events_on_every_fifth_and_on_records():
    ev = streaks.events_for(1, "KAT", streaks.analyze(log(30)), REC, "NYK", "2026-27")
    assert len(ev) == 1 and ev[0]["headline"] == "30 straight double-doubles to open the season."
    assert streaks.events_for(1, "KAT", streaks.analyze(log(31)), REC, "NYK", "2026-27") == []
    ev = streaks.events_for(1, "KAT", streaks.analyze(log(34)), REC, "BOS", "2026-27")
    assert ev[0]["headline"].startswith("Tied the NBA record")
    assert streaks.events_for(1, "KAT", streaks.analyze(log(35)), REC, "BOS", "2026-27")[0]["headline"].startswith("Passed")
