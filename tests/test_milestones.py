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


ALL3 = {"fg3m": {"url": "http://bbref/3", "rows": [
    {"name": "Stephen Curry", "total": 4291}, {"name": "James Harden", "total": 3442},
    {"name": "Ray Allen", "total": 2973}, {"name": "Klay Thompson", "total": 2965},
    {"name": "Damian Lillard", "total": 2860}]}}


def test_career_three_pointers_pass_ray_allen():
    tags = m.tags_for("Klay Thompson", {"fg3m": 2965}, {}, extra=ALL3)
    heads = [t["headline"] for t in tags]
    assert "Needs 9 3PM to pass Ray Allen for 3rd on the all-time 3-pointers made list." in heads
    assert any(t["kind"] == "round" and "3,000" in t["headline"] and t["needed"] == 35 for t in tags) is False  # 35 > reach 15


def test_round_number_within_reach_for_new_stats():
    t = m.tags_for("Big Man", {"blk": 1996}, {}, extra={})
    assert t[0]["headline"] == "Needs 4 BLK to reach 2,000 career blocks."


def test_franchise_record_and_round_number():
    board = {"url": "http://bbref/gsw", "stats": {"fg3m": [{"name": "Stephen Curry", "total": 4291},
                                                          {"name": "Klay Thompson", "total": 2481},
                                                          {"name": "Draymond Green", "total": 854}]}}
    tags = m.franchise_tags("Draymond Green", {"fg3m": 854}, board, "Warriors", True)
    assert tags == [] or all(t["scope"] == "franchise" for t in tags)
    t = m.franchise_tags("Klay Thompson", {"fg3m": 2481}, board, "Warriors", False)
    assert t == []      # 1,810 behind Curry, nothing close
    t = m.franchise_tags("Moses Moody", {"fg3m": 436}, {"url": "u", "stats": {"fg3m": [
        {"name": "Moses Moody", "total": 436}, {"name": "Sprewell", "total": 440}]}}, "Warriors", True)
    assert t[0]["headline"] == "Needs 5 3PM to pass Sprewell for 1st on the Warriors' all-time 3-pointers made list." \
        or "franchise record" in t[0]["headline"]


def test_franchise_round_number_headline():
    t = m.franchise_tags("A Guy", {"pts": 990}, None, "Hornets", True)
    assert t[0]["headline"] == "Needs 10 PTS to reach 1,000 points with the Hornets."


def test_parse_team_totals_skips_tot_rows_and_maps_franchise():
    d = {"teams": {"gs": {"id": "9", "abbreviation": "GS"}, "dal": {"id": "6", "abbreviation": "DAL"}},
         "categories": [
             {"name": "averages", "labels": ["GP"], "totals": ["10"], "statistics": [
                 {"teamId": "9", "season": {"displayName": "2025-26"}, "stats": ["30"]},
                 {"teamId": "6", "season": {"displayName": "2025-26"}, "stats": ["40"]},
                 {"season": {"displayName": "2025-26 Totals"}, "stats": ["70"]}]},
             {"name": "totals", "labels": ["FG", "3PT", "PTS"], "totals": ["1-2", "1-2", "9"], "statistics": [
                 {"teamId": "9", "season": {"displayName": "2025-26"}, "stats": ["10-20", "5-10", "30"]},
                 {"teamId": "6", "season": {"displayName": "2025-26"}, "stats": ["20-40", "7-14", "50"]},
                 {"season": {"displayName": "2025-26 Totals"}, "stats": ["30-60", "12-24", "80"]}]}]}
    out = m.parse_team_totals(d)
    gsw = m.team_id("GSW")
    assert out[gsw] == {"fgm": 10, "fg3m": 5, "pts": 30, "gp": 30}
    assert len(out) == 2


def test_leader_page_parsers():
    from app import leaders
    page = ('<tr><td>1.</td><td><strong><a href="/p">Stephen Curry</a>\n</strong></td><td>4291</td></tr>'
            '<tr><td>3.</td><td><a href="/p">Ray Allen</a>*\n</td><td>2,973</td></tr>')
    rows = leaders.parse_alltime(page)
    assert rows == [{"name": "Stephen Curry", "total": 4291, "active": True},
                    {"name": "Ray Allen", "total": 2973, "active": False}]
    team = ('<div id="leaders_fg3" data-apps=>\n<h4>3</h4><div><div class="first_place"><span class="rank">1.</span>'
            '<span class="who"><a href=\'/p\'>Stephen Curry</a></span>\n<span class="value"> 4291</span></div></div>'
            '\n<button class="x">Show</button></div>')
    assert leaders.parse_team(team) == {"fg3": [{"name": "Stephen Curry", "total": 4291}]}
