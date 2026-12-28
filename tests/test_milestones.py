from app import milestones as m

LISTS = {
    "fgm": {"label": "field goals made", "short": "FGM", "source": {"label": "src", "url": "http://x"},
            "rows": [{"name": "A One", "total": 15000}, {"name": "B Two", "total": 11330},
                     {"name": "Kevin Durant", "total": 11000, "espn_id": 1}, {"name": "C Three", "total": 10000}]},
}


def test_passing_next_player_uses_live_total_for_active_rows():
    live = {1: {"fgm": 11328}}
    tags = m.tags_for("Kevin Durant", {"fgm": 11328}, LISTS, fetch=lambda i: live.get(i))
    assert tags[0]["headline"].startswith("Needs 3 FGM to pass B Two for 2nd")


def test_too_far_away_gives_no_flag():
    assert m.tags_for("Kevin Durant", {"fgm": 11000}, LISTS, fetch=lambda i: None) == []


def test_round_number_and_entering_the_list():
    t = m.tags_for("New Guy", {"fgm": 9990}, LISTS, fetch=lambda i: None)
    kinds = {x["kind"]: x["headline"] for x in t}
    assert "to reach 10,000 career field goals made" in kinds["round"]
    assert "enter the all-time top 4" in kinds["rank"] or "pass C Three" in kinds["rank"]


def test_no_totals_no_flags():
    assert m.tags_for("Nobody", None, LISTS) == []


def test_parse_totals_and_ordinal():
    d = {"categories": [{"name": "totals", "labels": ["FG", "PTS"], "totals": ["11328-22516", "32828"]}]}
    assert m.parse_totals(d) == {"fgm": 11328, "pts": 32828}
    assert [m.ordinal(n) for n in (1, 2, 3, 7, 11, 22)] == ["1st", "2nd", "3rd", "7th", "11th", "22nd"]


def test_assists_and_triple_double_wording():
    lists = {"ast": {"label": "assists", "short": "AST", "source": {"label": "s", "url": "u"},
                     "rows": [{"name": "A", "total": 9100}, {"name": "B", "total": 9020}, {"name": "C", "total": 8000}]},
             "td3": {"label": "triple-doubles", "short": "TD", "source": {"label": "s", "url": "u"},
                     "rows": [{"name": "A", "total": 60}, {"name": "B", "total": 40}]}}
    t = m.tags_for("Me", {"ast": 9010, "td3": 59}, lists, fetch=lambda i: None)
    heads = [x["headline"] for x in t]
    assert any("Needs 11 AST to pass B for 2nd on the all-time assists list" in h for h in heads)
    td = m.tags_for("Me", {"td3": 60}, {"td3": lists["td3"]}, fetch=lambda i: None)
    assert td[0]["headline"] == "Needs 1 triple-double to pass A for 1st on the all-time triple-doubles list."
    assert m.amount("td3", 1, lists["td3"]) == "1 triple-double" and m.amount("gp", 3, {"short": "GP"}) == "3 games"


def test_parse_totals_all_categories():
    d = {"categories": [
        {"name": "totals", "labels": ["FG", "3PT", "FT", "REB", "AST", "BLK", "STL", "PTS"],
         "totals": ["8768-19996", "3446-9467", "8739-10129", "6902", "9001", "692", "1810", "29721"]},
        {"name": "averages", "labels": ["GP"], "totals": ["1,370"]},
        {"name": "miscellaneous", "labels": ["DD2", "TD3"], "totals": ["800", "75"]}]}
    assert m.parse_totals(d) == {"fgm": 8768, "pts": 29721, "ast": 9001, "reb": 6902, "stl": 1810, "blk": 692,
                                 "tpm": 3446, "ftm": 8739, "gp": 1370, "td3": 75}


def _snap(**players):
    return {pid: {"n": n, "t": t} for pid, (n, t) in players.items()}


def test_just_hit_round_number_and_rank_pass():
    lists = {"ast": {"label": "assists", "short": "AST", "source": {"label": "s", "url": "u"},
                     "rows": [{"name": "Isiah Thomas", "total": 9061}, {"name": "Oscar Robertson", "total": 9887},
                              {"name": "Other Retired", "total": 9000}]}}
    prev = _snap(**{"1": ("Jim Active", {"ast": 8999})})
    cur = _snap(**{"1": ("Jim Active", {"ast": 9001})})
    ev = m.just_hit(prev, cur, lists, "2026-12-04")
    kinds = {e["kind"]: e["headline"] for e in ev}
    assert kinds["round"] == "Reached 9,000 career assists."
    assert kinds["rank"] == "Passed Other Retired for 3rd on the all-time assists list."


def test_just_hit_ignores_unchanged_new_players_and_dedupes():
    lists = {}
    same = _snap(**{"1": ("A", {"pts": 5000})})
    assert m.just_hit(same, same, lists, "2026-12-04") == []
    assert m.just_hit({}, same, lists, "2026-12-04") == []
    e = {"key": "1|pts|round|6000", "date": "2026-12-04"}
    old = {"key": "1|pts|round|6000", "date": "2026-12-03"}
    ancient = {"key": "2|pts|round|7000", "date": "2026-11-01"}
    assert m.merge_recent([old, ancient], [e], "2026-12-04") == [e]


# ---------------------------------------------------------------------------- franchise records
FR = {"_source": {"label": "Basketball-Reference franchise career leaders", "checked": "2026-12-27"},
      "labels": {"pts": "points", "ast": "assists"},
      "teams": {"NYK": {"pts": [{"name": "Patrick Ewing", "total": 23665}, {"name": "Walt Frazier", "total": 14617},
                                {"name": "Willis Reed", "total": 12183}, {"name": "Allan Houston", "total": 11165}]}}}


def test_franchise_tag_for_passing_a_franchise_leader():
    mine = lambda pid, team: {"pts": 11130}  # noqa: E731
    t = m.franchise_tags("Some Guy", "NYK", "Knicks", FR, player_id=1, fetch=mine)[0]
    assert t["kind"] == "franchise" and t["needed"] == 36
    assert t["headline"] == "Needs 36 points to pass Allan Houston for 4th on the Knicks all-time points list."


def test_franchise_tag_for_the_franchise_record():
    mine = lambda pid, team: {"pts": 23630}  # noqa: E731
    t = m.franchise_tags("Some Guy", "NYK", "Knicks", FR, player_id=1, fetch=mine)[0]
    assert t["headline"] == "Needs 36 points to pass Patrick Ewing and become the Knicks all-time leader in points."


def test_franchise_tag_quiet_when_far_or_already_leader():
    far = lambda pid, team: {"pts": 5000}  # noqa: E731
    assert m.franchise_tags("Some Guy", "NYK", "Knicks", FR, player_id=1, fetch=far) == []
    leader = lambda pid, team: {"pts": 30000}  # noqa: E731
    assert m.franchise_tags("Some Guy", "NYK", "Knicks", FR, player_id=1, fetch=leader) == []


def test_parse_team_totals_sums_seasons_by_team():
    data = {"teams": {"a": {"id": "18", "abbreviation": "NY"}},
            "categories": [{"name": "totals", "labels": ["FG", "PTS", "AST"],
                            "statistics": [{"teamId": "18", "stats": ["100-200", "250", "40"]},
                                           {"teamId": "18", "stats": ["50-90", "120", "10"]}]}]}
    out = m.parse_team_totals(data)
    assert out["NYK"] == {"pts": 370, "fgm": 150, "ast": 50}
