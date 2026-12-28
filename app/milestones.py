"""Milestone flags: a player close to passing someone on an all-time NBA list, or to a round career number.

Career totals come from ESPN every build. The all-time lists (config/alltime.yaml) hold each source's published
numbers for retired players, which never change; active players on a list are refreshed from ESPN so a rank is never
computed from a stale total. Regular season only, which is what the record books count."""
import logging
from functools import lru_cache

import yaml

from . import config
from .net import NotFound
from .rules import norm_name

log = logging.getLogger("nba")
LISTS_PATH = config.ROOT / "config" / "alltime.yaml"

# How close counts as "within reach". Past this, the flag is noise.
# Most one player can realistically add in a single game. Past this, the flag is noise.
REACH = {"pts": 45, "fgm": 16, "ast": 14, "reb": 20, "stl": 6, "blk": 7, "tpm": 9, "ftm": 14, "td3": 1, "gp": 1}
# (step, minimum career total before round numbers matter)
ROUND = {"pts": (1000, 5000), "fgm": (1000, 2000), "ast": (1000, 3000), "reb": (1000, 3000), "stl": (500, 1000),
         "blk": (500, 1000), "tpm": (500, 1000), "ftm": (1000, 3000), "td3": (25, 50), "gp": (500, 1000)}
# Furthest down a list a "pass him for Nth" flag is worth showing. Points and field goals keep their whole lists.
MAX_RANK = {"pts": 30, "fgm": 25}
MAX_RANK_DEFAULT = 20
UNIT = {"td3": ("triple-double", "triple-doubles"), "gp": ("game", "games")}  # wording for counts that read badly as an abbreviation


def amount(stat: str, n: int, spec: dict) -> str:
    u = UNIT.get(stat)
    return f"{n} {u[0] if n == 1 else u[1]}" if u else f"{n} {spec['short']}"


def ordinal(n: int) -> str:
    return f"{n}{'th' if 10 <= n % 100 <= 20 else {1: 'st', 2: 'nd', 3: 'rd'}.get(n % 10, 'th')}"


def _num(v) -> int:
    return int(str(v).split("-")[0].replace(",", ""))


def parse_totals(data: dict):
    """ESPN athlete stats JSON -> regular-season career totals {'pts','fgm','ast','reb','stl','blk','tpm','ftm'} plus
    'gp' and 'td3' when ESPN has them, or None. Made shots come from the 'made-attempted' columns."""
    cats = {c.get("name"): dict(zip(c.get("labels", []), c.get("totals", []))) for c in data.get("categories", []) if c.get("totals")}
    vals = cats.get("totals")
    if not vals:
        return None
    try:
        out = {"fgm": _num(vals["FG"]), "pts": _num(vals["PTS"])}
    except (KeyError, ValueError):
        return None
    for key, col in (("ast", "AST"), ("reb", "REB"), ("stl", "STL"), ("blk", "BLK"), ("tpm", "3PT"), ("ftm", "FT")):
        try:
            out[key] = _num(vals[col])
        except (KeyError, ValueError):
            pass
    for key, cat, col in (("gp", "averages", "GP"), ("td3", "miscellaneous", "TD3")):
        try:
            out[key] = _num(cats[cat][col])
        except (KeyError, ValueError):
            pass
    return out


def load_lists() -> dict:
    return yaml.safe_load(LISTS_PATH.read_text()) or {}


@lru_cache(maxsize=None)
def _raw(player_id: int):
    from .sources import espn
    try:
        return espn._get(f"{espn.WEB}/athletes/{player_id}/stats")
    except NotFound:
        return None
    except Exception as exc:  # a failed lookup must never break the build; the flag just doesn't show
        log.warning("career totals failed for %s: %s", player_id, exc)
        return None


def _fetch(player_id: int):
    data = _raw(player_id)
    return parse_totals(data) if data else None


def parse_team_totals(data: dict) -> dict:
    """ESPN athlete stats JSON -> {team abbreviation: {stat: regular-season total with that team}}, from the season rows."""
    from .sources import espn
    out: dict = {}
    teams = {t["id"]: t for t in data.get("teams", {}).values()}
    for cat in data.get("categories", []):
        name = cat.get("name")
        cols = {"totals": (("pts", "PTS"), ("fgm", "FG"), ("ast", "AST"), ("reb", "REB"), ("stl", "STL"), ("blk", "BLK"),
                           ("tpm", "3PT"), ("ftm", "FT")),
                "averages": (("gp", "GP"),), "miscellaneous": (("td3", "TD3"),)}.get(name)
        if not cols:
            continue
        labels = cat.get("labels", [])
        for row in cat.get("statistics", []):
            t = teams.get(str(row.get("teamId")))
            tid = espn.team_id(t["abbreviation"]) if t else None
            if not tid:
                continue
            vals = dict(zip(labels, row.get("stats", [])))
            acc = out.setdefault(espn.abbr(tid), {})
            for key, col in cols:
                try:
                    acc[key] = acc.get(key, 0) + _num(vals[col])
                except (KeyError, ValueError):
                    pass
    return out


def team_totals(player_id: int, team: str):
    data = _raw(int(player_id))
    return parse_team_totals(data).get(team) if data else None


FRANCHISE_PATH = config.ROOT / "config" / "franchise.yaml"
FRANCHISE_MIN_RANK = 10
FRANCHISE_MIN_LIST = {"td3": 10}   # a 'top 10' of players with 2 or 3 triple-doubles is not worth a flag


def load_franchise() -> dict:
    try:
        return yaml.safe_load(FRANCHISE_PATH.read_text()) or {}
    except (OSError, yaml.YAMLError):
        return {}


def franchise_tags(name: str, team: str, team_nick: str, franchise: dict, skip: set | None = None, fetch=team_totals,
                   player_id: int | None = None, alltime: dict | None = None) -> list[dict]:
    """Closing in on a franchise career record or a spot on a franchise top-10 list (max 1 tag)."""
    lists = (franchise.get("teams") or {}).get(team)
    if not lists or player_id is None:
        return []
    labels, src0, me, out = franchise.get("labels", {}), franchise["_source"], norm_name(name), []
    mine = fetch(player_id, team)
    if not mine:
        return []
    for stat, rows0 in lists.items():
        if stat in (skip or ()) or stat not in mine or not rows0:
            continue
        label = labels.get(stat, stat)
        have, need_cap = mine[stat], REACH.get(stat, 0)
        rows = sorted(({"name": r["name"], "key": norm_name(r["name"]),
                        "total": (fetch(r["espn_id"], team) or {}).get(stat, r["total"]) if r.get("espn_id") else r["total"]}
                       for r in rows0), key=lambda r: -r["total"])
        others = [r for r in rows if r["key"] != me]
        ahead = [r for r in others if r["total"] >= have]
        spec = {"label": label, "short": ((alltime or {}).get(stat) or {}).get("short", label)}
        if not ahead:
            continue                       # already the franchise leader
        nxt = ahead[-1]
        rank_if = len([r for r in others if r["total"] > nxt["total"]]) + 1
        needed = nxt["total"] - have + 1
        if needed > need_cap or rank_if > min(len(rows), FRANCHISE_MIN_RANK) or nxt["total"] < FRANCHISE_MIN_LIST.get(stat, 0):
            continue
        if rank_if == 1:
            head = (f"Needs {amount(stat, needed, spec)} to pass {nxt['name']} and become the {team_nick} all-time "
                    f"leader in {label}.")
            score = 55
        else:
            head = f"Needs {amount(stat, needed, spec)} to pass {nxt['name']} for {ordinal(rank_if)} on the {team_nick} all-time {label} list."
            score = 40 - 2 * rank_if
        out.append({"category": "Milestone", "kind": "franchise", "stat": stat, "confidence": "high", "headline": head,
                    "needed": needed, "current": have,
                    "detail": f"{name} has {have:,} regular-season {label} with the {team_nick}; {nxt['name']} has "
                              f"{nxt['total']:,}. His total is through the last finished game; the list is Basketball-Reference's "
                              f"franchise leaders (checked {src0['checked']}).",
                    "sources": [{"label": src0["label"], "url": f"https://www.basketball-reference.com/teams/"},
                                {"label": "ESPN career totals", "url": "https://www.espn.com/nba/"}],
                    "_score": score})
    return sorted(out, key=lambda t: -t["_score"])[:1]


def totals(player_id: int):
    return _fetch(int(player_id))


def live_rows(lists: dict, stat: str, fetch=totals) -> list[dict]:
    """The list for one stat, with active players' totals replaced by today's ESPN number. Highest first."""
    rows = []
    for r in lists[stat]["rows"]:
        total = r["total"]
        if r.get("espn_id"):
            t = fetch(r["espn_id"])
            if t and stat in t:
                total = t[stat]
        rows.append({"name": r["name"], "key": norm_name(r["name"]), "total": total})
    return sorted(rows, key=lambda r: -r["total"])


def tags_for(name: str, tot: dict | None, lists: dict, fetch=totals) -> list[dict]:
    if not tot or not lists:
        return []
    me, out = norm_name(name), []
    for stat, spec in lists.items():
        if stat not in tot:
            continue
        have, need_cap = tot[stat], REACH.get(stat, 0)
        max_rank = MAX_RANK.get(stat, MAX_RANK_DEFAULT)
        rows = live_rows(lists, stat, fetch)
        src = [{"label": spec["source"]["label"], "url": spec["source"]["url"]}]
        # 1) passing someone on the all-time list
        others = [r for r in rows if r["key"] != me]
        ahead = [r for r in others if r["total"] >= have]
        if ahead:
            nxt = ahead[-1]                      # closest player at or above him
            # passing nxt puts him just above him: his new rank is nxt's current rank (ties share the better rank)
            rank_if_passed = len([r for r in others if r["total"] > nxt["total"]]) + 1
            needed = nxt["total"] - have + 1
            if needed <= need_cap and rank_if_passed <= min(len(rows), max_rank):
                now_rank = len([r for r in others if r["total"] > have]) + 1
                if now_rank <= len(rows):
                    tag = (f"Needs {amount(stat, needed, spec)} to pass {nxt['name']} for {ordinal(rank_if_passed)} "
                           f"on the all-time {spec['label']} list.")
                else:
                    tag = (f"Needs {amount(stat, needed, spec)} to pass {nxt['name']} and enter the all-time "
                           f"top {len(rows)} in {spec['label']}.")
                    rank_if_passed = len(rows)
                out.append({"category": "Milestone", "kind": "rank", "stat": stat, "confidence": "high",
                            "headline": tag, "needed": needed, "current": have,
                            "detail": f"{name} has {have:,} career regular-season {spec['label']}; {nxt['name']} has "
                                      f"{nxt['total']:,}. Totals are through the last finished game.",
                            "sources": src + [{"label": "ESPN career totals",
                                               "url": "https://www.espn.com/nba/"}],
                            "_score": 60 - 3 * rank_if_passed if rank_if_passed <= 10 else 25})
        # 2) round career number
        step, floor = ROUND.get(stat, (0, 0))
        if step and have >= floor:
            target = (have // step + 1) * step
            needed = target - have
            if needed <= need_cap:
                out.append({"category": "Milestone", "kind": "round", "stat": stat, "confidence": "high",
                            "headline": f"Needs {amount(stat, needed, spec)} to reach {target:,} career {spec['label']}.",
                            "needed": needed, "current": have,
                            "detail": f"{name} has {have:,} career regular-season {spec['label']}. "
                                      f"Totals are through the last finished game.",
                            "sources": [{"label": "ESPN career totals", "url": "https://www.espn.com/nba/"}],
                            "_score": 20})
    return sorted(out, key=lambda t: -t["_score"])[:2]


# ----------------------------------------------------------------------------------------------- just hit
# Each build records every rostered player's career totals. The next build compares against that record, so a
# milestone is reported the first time it shows up in ESPN's totals (round number reached, or an all-time spot passed).
STATE = config.OUT / "milestones_state.json"
RECENT = config.OUT / "milestones.json"
KEEP_DAYS = 7
MIN_PLAYERS = 350      # a snapshot with fewer players than this means ESPN failed part-way: don't trust it


def active_players() -> dict[int, str]:
    """{espn id: name} for everyone on a current NBA roster."""
    from .sources import espn
    out = {}
    for t in espn._get(f"{espn.SITE}/teams")["sports"][0]["leagues"][0]["teams"]:
        try:
            for a in espn._get(f"{espn.SITE}/teams/{t['team']['id']}/roster").get("athletes", []):
                out[int(a["id"])] = a["fullName"]
        except Exception as exc:
            log.warning("roster failed for %s: %s", t["team"].get("abbreviation"), exc)
    return out


def snapshot(players: dict[int, str], fetch=totals, workers: int = 6) -> dict:
    from concurrent.futures import ThreadPoolExecutor
    ids = list(players)
    with ThreadPoolExecutor(workers) as ex:
        res = list(ex.map(fetch, ids))
    return {str(i): {"n": players[i], "t": t} for i, t in zip(ids, res) if t}


def _others(lists: dict, stat: str, snap: dict, me: str) -> list[tuple[str, int]]:
    rows = []
    for r in lists[stat]["rows"]:
        total = r["total"]
        s = snap.get(str(r.get("espn_id"))) if r.get("espn_id") else None
        if s and stat in s["t"]:
            total = s["t"][stat]
        if norm_name(r["name"]) != me:
            rows.append((r["name"], total))
    return rows


def just_hit(prev: dict, cur: dict, lists: dict, date: str) -> list[dict]:
    """Milestones that appeared between two snapshots ({id: {"n": name, "t": totals}})."""
    events = []
    for pid, now in cur.items():
        before = prev.get(pid)
        if not before:
            continue
        name, me = now["n"], norm_name(now["n"])
        for stat, have in now["t"].items():
            was = before["t"].get(stat)
            if was is None or have <= was:
                continue
            spec = lists.get(stat)
            label = spec["label"] if spec else stat
            step, floor = ROUND.get(stat, (0, 0))
            if step:
                target = have // step * step
                if target >= floor and was < target <= have:
                    events.append({"key": f"{pid}|{stat}|round|{target}", "id": int(pid), "name": name, "stat": stat, "kind": "round",
                                   "headline": f"Reached {target:,} career {label}.",
                                   "detail": f"{name} now has {have:,} career regular-season {label}, through the last finished game.",
                                   "sources": [{"label": "ESPN career totals", "url": "https://www.espn.com/nba/"}], "date": date})
            if spec:
                old = _others(lists, stat, prev, me)
                new = _others(lists, stat, cur, me)
                top = MAX_RANK.get(stat, MAX_RANK_DEFAULT)
                old_rank = 1 + sum(1 for _, t in old if t > was)
                new_rank = 1 + sum(1 for _, t in new if t > have)
                old_t = dict(old)
                passed = sorted([(t, n) for (n, t) in new if old_t.get(n, -1) >= was and t < have], reverse=True)
                if passed and new_rank < old_rank and new_rank <= top:
                    who = [n for _, n in passed[:2]]
                    events.append({"key": f"{pid}|{stat}|rank|{new_rank}", "id": int(pid), "name": name, "stat": stat, "kind": "rank",
                                   "headline": f"Passed {' and '.join(who)} for {ordinal(new_rank)} on the all-time {label} list.",
                                   "detail": f"{name} now has {have:,} career regular-season {label}, through the last finished game.",
                                   "sources": [{"label": spec["source"]["label"], "url": spec["source"]["url"]},
                                               {"label": "ESPN career totals", "url": "https://www.espn.com/nba/"}], "date": date})
    return events


def merge_recent(old: list[dict], new: list[dict], today: str) -> list[dict]:
    from datetime import date, timedelta
    cutoff = (date.fromisoformat(today) - timedelta(days=KEEP_DAYS)).isoformat()
    seen, out = set(), []
    for e in new + old:                       # newest first; a milestone is only ever listed once
        if e["key"] in seen or e["date"] < cutoff:
            continue
        seen.add(e["key"]); out.append(e)
    return sorted(out, key=lambda e: e["date"], reverse=True)


def recap(today: str | None = None) -> int:
    """Run once per build. Returns the number of new milestones found. Never raises: a failure just means no recap this build."""
    import json
    from datetime import datetime
    from zoneinfo import ZoneInfo
    try:
        today = today or datetime.now(ZoneInfo(config.TZ)).date().isoformat()
        lists = load_lists()
        cur = snapshot(active_players())
        if len(cur) < MIN_PLAYERS:
            log.warning("milestone recap skipped: only %d players had totals", len(cur))
            return 0
        prev = json.loads(STATE.read_text()).get("players", {}) if STATE.exists() else {}
        new = just_hit(prev, cur, lists, today) if prev else []
        old = json.loads(RECENT.read_text()).get("events", []) if RECENT.exists() else []
        config.OUT.mkdir(parents=True, exist_ok=True)
        RECENT.write_text(json.dumps({"updated": today, "events": merge_recent(old, new, today)}, indent=1))
        STATE.write_text(json.dumps({"date": today, "players": cur}, separators=(",", ":")))
        log.info("milestone recap: %d players, %d new", len(cur), len(new))
        return len(new)
    except Exception as exc:
        log.warning("milestone recap failed: %s", exc)
        return 0


def add_events(new: list[dict], today: str) -> None:
    """Add events found during the build (streaks) to the 'just hit' list. Never raises."""
    import json
    try:
        old = json.loads(RECENT.read_text()).get("events", []) if RECENT.exists() else []
        config.OUT.mkdir(parents=True, exist_ok=True)
        RECENT.write_text(json.dumps({"updated": today, "events": merge_recent(old, new, today)}, indent=1))
    except Exception as exc:
        log.warning("could not save streak events: %s", exc)
