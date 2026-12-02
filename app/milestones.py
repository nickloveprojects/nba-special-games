"""Milestone flags for every player in a game: a player close to a round career number, or to passing someone on a
list, for points, field goals, 3-pointers, free throws, rebounds, assists, steals, blocks and games played.

Two scopes, same rules:
  * career: all-time NBA lists (points and field goals from config/alltime.yaml, the rest from Basketball-Reference's
    career leaders pages, see leaders.py)
  * franchise: the player's total with one team (summed from ESPN's per-season rows) against that team's career
    leaders on Basketball-Reference. Checked for the player's own team and for the opponent he is facing.

Career totals come from ESPN every build, so a player's own number is never stale. Retired players on the
hand-written lists never change; active players on those lists are refreshed from ESPN. Regular season only, which is
what the record books count."""
import logging
from functools import lru_cache

import yaml

from . import config
from .net import NotFound
from .rules import norm_name
from .teams_geo import team_id

log = logging.getLogger("nba")
LISTS_PATH = config.ROOT / "config" / "alltime.yaml"

# key -> ESPN label, wording, how close counts as "within reach", round-number step and the career total before
# round numbers matter. Past "reach" the flag is noise.
STATS = {
    "pts":  {"espn": "PTS", "short": "PTS", "label": "points",              "reach": 45, "step": 1000, "floor": 5000},
    "fgm":  {"espn": "FG",  "short": "FGM", "label": "field goals made",    "reach": 16, "step": 1000, "floor": 2000},
    "fg3m": {"espn": "3PT", "short": "3PM", "label": "3-pointers made",     "reach": 15, "step": 500,  "floor": 1000},
    "ftm":  {"espn": "FT",  "short": "FTM", "label": "free throws made",    "reach": 20, "step": 1000, "floor": 2000},
    "reb":  {"espn": "REB", "short": "REB", "label": "rebounds",            "reach": 25, "step": 1000, "floor": 3000},
    "ast":  {"espn": "AST", "short": "AST", "label": "assists",             "reach": 20, "step": 1000, "floor": 3000},
    "stl":  {"espn": "STL", "short": "STL", "label": "steals",              "reach": 8,  "step": 500,  "floor": 1000},
    "blk":  {"espn": "BLK", "short": "BLK", "label": "blocks",              "reach": 8,  "step": 500,  "floor": 1000},
    "gp":   {"espn": "GP",  "short": "GP",  "label": "games played",        "reach": 6,  "step": 500,  "floor": 500},
}
MADE = {"FG", "3PT", "FT"}          # ESPN shows these as "made-attempted"
MAX_TAGS = 4
FRANCHISE_TOP = 10                  # Basketball-Reference's team pages list the top 10 per stat


def ordinal(n: int) -> str:
    return f"{n}{'th' if 10 <= n % 100 <= 20 else {1: 'st', 2: 'nd', 3: 'rd'}.get(n % 10, 'th')}"


def _num(v) -> int:
    s = str(v).split("-")[0].replace(",", "")
    return int(s)


def _row_values(labels: list, values: list) -> dict:
    vals = dict(zip(labels, values))
    out = {}
    for stat, spec in STATS.items():
        if spec["espn"] in vals:
            try:
                out[stat] = _num(vals[spec["espn"]])
            except ValueError:
                pass
    return out


def parse_totals(data: dict):
    """ESPN athlete stats JSON -> {stat: career regular-season total}, or None. GP comes from the averages table."""
    cats = {c.get("name"): c for c in data.get("categories", [])}
    tot = cats.get("totals")
    if not tot or not tot.get("totals"):
        return None
    out = _row_values(tot["labels"], tot["totals"])
    avg = cats.get("averages")
    if avg and avg.get("totals"):
        out.update({k: v for k, v in _row_values(avg["labels"], avg["totals"]).items() if k == "gp"})
    return out or None


def parse_team_totals(data: dict) -> dict:
    """ESPN athlete stats JSON -> {NBA team id: {stat: total with that team}}. The per-season 'Totals' rows carry no
    teamId (they are the sum of a traded season's stints), so only the per-team rows are added up. ESPN keeps one
    id per franchise across moves (Seattle seasons count as Oklahoma City's)."""
    cats = {c.get("name"): c for c in data.get("categories", [])}
    nba = {str(t["id"]): team_id(t.get("abbreviation")) for t in data.get("teams", {}).values()}
    out: dict = {}
    gp = {}
    avg = cats.get("averages")
    if avg:
        for r in avg.get("statistics", []):
            if r.get("teamId") is not None:
                try:
                    gp[(str(r["teamId"]), r["season"]["displayName"])] = _num(r["stats"][avg["labels"].index("GP")])
                except (KeyError, ValueError, IndexError):
                    pass
    tot = cats.get("totals")
    for r in (tot or {}).get("statistics", []):
        if r.get("teamId") is None:
            continue
        try:
            vals = _row_values(tot["labels"], r["stats"])
        except (KeyError, ValueError):
            continue
        g = gp.get((str(r["teamId"]), r["season"]["displayName"]))
        if g is not None:
            vals["gp"] = g
        tid = nba.get(str(r["teamId"]))
        if not tid:
            continue
        t = out.setdefault(tid, {})
        for k, v in vals.items():
            t[k] = t.get(k, 0) + v
    return out


def load_lists() -> dict:
    return yaml.safe_load(LISTS_PATH.read_text()) or {}


@lru_cache(maxsize=None)
def _profile(player_id: int):
    from .sources import espn
    try:
        data = espn._get(f"{espn.WEB}/athletes/{player_id}/stats")
        return parse_totals(data), parse_team_totals(data)
    except NotFound:
        return None, {}
    except Exception as exc:  # a failed lookup must never break the build; the flag just doesn't show
        log.warning("career totals failed for %s: %s", player_id, exc)
        return None, {}


def totals(player_id: int):
    return _profile(int(player_id))[0]


def team_totals(player_id: int) -> dict:
    return _profile(int(player_id))[1]


def live_rows(lists: dict, stat: str, fetch=totals) -> list[dict]:
    """The hand-written list for one stat, with active players' totals replaced by today's ESPN number."""
    rows = []
    for r in lists[stat]["rows"]:
        total = r["total"]
        if r.get("espn_id"):
            t = fetch(r["espn_id"])
            if t and stat in t:
                total = t[stat]
        rows.append({"name": r["name"], "key": norm_name(r["name"]), "total": total})
    return sorted(rows, key=lambda r: -r["total"])


def _rows(raw: list[dict]) -> list[dict]:
    return sorted(({"name": r["name"], "key": norm_name(r["name"]), "total": r["total"]} for r in raw),
                  key=lambda r: -r["total"])


def _scope_tags(name: str, stat: str, have: int, rows: list[dict], src: list, scope: dict) -> list[dict]:
    """Rank and round-number flags for one stat in one scope (career or one franchise)."""
    spec, me, out = STATS[stat], norm_name(name), []
    others = [r for r in rows if r["key"] != me]
    ahead = [r for r in others if r["total"] >= have]
    n_list = len(rows)
    if ahead:
        nxt = ahead[-1]                            # closest player at or above him
        rank_if_passed = len([r for r in others if r["total"] > nxt["total"]]) + 1   # ties share the better rank
        needed = nxt["total"] - have + 1
        now_rank = len([r for r in others if r["total"] > have]) + 1
        if needed <= spec["reach"] and rank_if_passed <= n_list:
            if now_rank <= n_list:
                if rank_if_passed == 1 and scope["record"]:
                    tag = f"Needs {needed} {spec['short']} to pass {nxt['name']} for {scope['record']}."
                else:
                    tag = (f"Needs {needed} {spec['short']} to pass {nxt['name']} for {ordinal(rank_if_passed)} "
                           f"on {scope['list']}.")
            else:
                tag = (f"Needs {needed} {spec['short']} to pass {nxt['name']} and enter {scope['top'].format(n=n_list)}.")
                rank_if_passed = n_list
            out.append({"category": "Milestone", "kind": "rank", "scope": scope["kind"], "stat": stat,
                        "confidence": "high", "headline": tag, "needed": needed, "current": have,
                        "detail": f"{name} has {have:,} {scope['own']} {spec['label']}; {nxt['name']} has "
                                  f"{nxt['total']:,}. Totals are through the last finished game.",
                        "sources": src,
                        "_score": scope["rank_base"] - 3 * rank_if_passed if rank_if_passed <= 10 else 25})
    step = spec["step"]
    floor = spec["floor"] if scope["kind"] == "career" else step // 2   # franchise totals start lower
    if have >= floor:
        target = (have // step + 1) * step
        needed = target - have
        if needed <= spec["reach"]:
            out.append({"category": "Milestone", "kind": "round", "scope": scope["kind"], "stat": stat,
                        "confidence": "high",
                        "headline": f"Needs {needed} {spec['short']} to reach {target:,} {scope['round']} {spec['label']}.",
                        "needed": needed, "current": have,
                        "detail": f"{name} has {have:,} {scope['own']} {spec['label']}. "
                                  f"Totals are through the last finished game.",
                        "sources": [{"label": "ESPN career totals", "url": "https://www.espn.com/nba/"}],
                        "_score": scope["round_score"]})
    return out


CAREER = {"kind": "career", "own": "career regular-season", "round": "career", "record": "",
          "top": "the all-time top {n}", "rank_base": 60, "round_score": 20}


def career_tags(name: str, tot: dict | None, lists: dict, extra: dict | None = None, fetch=totals) -> list[dict]:
    """lists: hand-written lists (points, field goals). extra: {stat: {"url", "rows"}} from leaders.alltime()."""
    if not tot:
        return []
    out = []
    for stat, spec in STATS.items():
        if stat not in tot:
            continue
        if stat in (lists or {}):
            rows = live_rows(lists, stat, fetch)
            ls = lists[stat]
            src = [{"label": ls["source"]["label"], "url": ls["source"]["url"]},
                   {"label": "ESPN career totals", "url": "https://www.espn.com/nba/"}]
            label = ls["label"]
        elif extra and extra.get(stat):
            rows = _rows(extra[stat]["rows"])
            src = [{"label": "Basketball-Reference career leaders", "url": extra[stat]["url"]},
                   {"label": "ESPN career totals", "url": "https://www.espn.com/nba/"}]
            label = spec["label"]
        else:
            rows, src, label = [], [], spec["label"]
        scope = dict(CAREER, list=f"the all-time {label} list")
        if rows:
            out += _scope_tags(name, stat, tot[stat], rows, src, scope)
        else:     # no list available: a round number still needs nothing but the player's own total
            out += [t for t in _scope_tags(name, stat, tot[stat], [], [], scope) if t["kind"] == "round"]
    return out


def franchise_tags(name: str, team_tot: dict | None, board: dict | None, team_name: str, current: bool) -> list[dict]:
    """team_tot: the player's {stat: total} with this franchise. board: leaders.franchise() for it."""
    if not team_tot:
        return []
    out = []
    me = norm_name(name)
    for stat in STATS:
        if stat not in team_tot:
            continue
        raw = (board or {}).get("stats", {}).get(stat) or []
        rows = _rows(raw)
        have = team_tot[stat]
        listed = next((r for r in rows if r["key"] == me), None)
        if listed:
            have = listed["total"]          # the list's own number keeps "pass X" internally consistent
        src = ([{"label": f"Basketball-Reference {team_name} career leaders", "url": board["url"]}] if board else []) + \
              [{"label": "ESPN career totals", "url": "https://www.espn.com/nba/"}]
        scope = {"kind": "franchise", "own": f"regular-season ({team_name})", "round": f"{team_name}",
                 "record": f"the {team_name} franchise record in {STATS[stat]['label']}",
                 "list": f"the {team_name}' all-time {STATS[stat]['label']} list",
                 "top": f"the {team_name}' top {{n}} in {STATS[stat]['label']}",
                 "rank_base": 45 if current else 35, "round_score": 12}
        tags = _scope_tags(name, stat, have, rows if board else [], src, scope)
        for t in tags:
            if t["kind"] == "round":
                t["headline"] = (f"Needs {t['needed']} {STATS[stat]['short']} to reach {t['current'] + t['needed']:,} "
                                 f"{STATS[stat]['label']} with the {team_name}.")
        out += tags
    return out


def tags_for(name: str, tot: dict | None, lists: dict, fetch=totals, extra: dict | None = None,
             franchises: list | None = None) -> list[dict]:
    """All milestone tags for one player, best first. franchises: [(team_totals, board, team_name, is_current)]."""
    out = career_tags(name, tot, lists, extra, fetch)
    for team_tot, board, team_name, current in franchises or []:
        out += franchise_tags(name, team_tot, board, team_name, current)
    return sorted(out, key=lambda t: -t["_score"])[:MAX_TAGS]
