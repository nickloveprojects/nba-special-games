"""Double-double streaks and how they compare with league and franchise records (config/records.yaml).

A streak counts consecutive games a player played with a double-double; a game he sat out does not break it.
Only points, rebounds and assists are checked: a double-double that needs steals or blocks is too rare to matter,
and the label on the card says which categories were counted."""
from __future__ import annotations
import logging
import yaml
from . import config

log = logging.getLogger(__name__)
PATH = config.ROOT / "config" / "records.yaml"
NEAR = 8          # show a record only when the streak is this close to it
MIN_STREAK = 10   # shortest streak worth mentioning
CATS = ("pts", "reb", "ast")


def load_records() -> list[dict]:
    try:
        return (yaml.safe_load(PATH.read_text()) or {}).get("streaks", [])
    except (OSError, yaml.YAMLError):
        return []


def is_dd(g: dict) -> bool:
    return sum(1 for k in CATS if (g.get(k) or 0) >= 10) >= 2


def analyze(games: list[dict]) -> dict | None:
    """games: one season's game log, newest first. Returns the current streak, or None when it is 0."""
    done = [g for g in games if not g.get("playoff") and g.get("result")]   # finished regular-season games only
    if not done:
        return None
    n = 0
    for g in done:
        if not is_dd(g):
            break
        n += 1
    if n == 0:
        return None
    return {"n": n, "opening": n == len(done), "last_date": done[0]["date"], "first_date": done[n - 1]["date"]}


def _applicable(records, info, team):
    out = []
    for r in records:
        if r.get("stat") != "dd" or r.get("team") not in (None, team):
            continue
        if r["scope"] == "opening" and not info["opening"]:
            continue
        out.append(r)
    return out


def _record_text(r):
    yrs = f", {r['years']}" if r.get("years") else ""
    return f"the {r['label']} ({r['n']}, {r['holder']}{yrs})"


def standing(info: dict, records: list[dict], team: str) -> dict:
    """Closest record still ahead (or just reached) and the ones already passed."""
    n = info["n"]
    app = _applicable(records, info, team)
    ahead = sorted([r for r in app if r["n"] >= n and r["n"] - n <= NEAR], key=lambda r: r["n"])
    passed = sorted([r for r in app if r["n"] < n], key=lambda r: -r["n"])
    return {"target": ahead[0] if ahead else None, "passed": passed}


def tags_for(name: str, info: dict | None, records: list[dict], team: str, team_name: str = "") -> list[dict]:
    if not info or info["n"] < MIN_STREAK:
        return []
    n = info["n"]
    st = standing(info, records, team)
    what = "straight double-doubles to open the season" if info["opening"] else "straight double-doubles"
    tgt = st["target"]
    if tgt:
        gap = tgt["n"] - n
        if gap == 0:
            tail = f"That ties {_record_text(tgt)}; one more passes it."
        else:
            tail = f"Needs {gap} more to tie {_record_text(tgt)}; {gap + 1} to pass it."
        score = 80 - 3 * gap
    else:
        tail = ""
        score = 30
    head = f"{n} {what}." + (f" {tail}" if tail else "")
    passed = [f"already past {_record_text(r)}" for r in st["passed"] if r.get("team")]
    detail = (f"{name} has a double-double in each of his last {n} games played"
              f"{' this season, starting with the opener' if info['opening'] else ''} "
              f"({info['first_date']} to {info['last_date']}). Counts games with 10 or more in two of points, rebounds and "
              f"assists; a game he missed does not break a streak, which is how the NBA counts it.")
    if passed:
        detail += " He is " + " and ".join(passed) + "."
    srcs, seen = [{"label": "ESPN game log", "url": "https://www.espn.com/nba/"}], set()
    for r in ([tgt] if tgt else []) + st["passed"][:1]:
        if r["source"]["url"] not in seen:
            seen.add(r["source"]["url"]); srcs.append(r["source"])
    if not tgt and not passed and n < 15:
        return []          # a streak with no record in range is only worth a card line when it is long
    return [{"category": "Milestone", "kind": "streak", "stat": "dd", "confidence": "high", "headline": head,
             "detail": detail, "needed": (tgt["n"] - n) if tgt else None, "current": n, "sources": srcs, "_score": score}]


def events_for(pid: int, name: str, info: dict | None, records: list[dict], team: str, season: str) -> list[dict]:
    """A line for the 'Milestones just hit' strip: every 5th straight, and each time a record is tied or passed."""
    if not info or info["n"] < MIN_STREAK:
        return []
    n = info["n"]
    out = []
    why = None
    for r in _applicable(records, info, team):
        if n == r["n"]:
            why = (f"tie-{r['id']}", f"Tied {_record_text(r)}.")
        elif n == r["n"] + 1:
            why = (f"pass-{r['id']}", f"Passed {_record_text(r)}.")
    if not why and n % 5 == 0:
        why = (f"n{n}", f"{n} straight double-doubles" + (" to open the season." if info["opening"] else "."))
    if why:
        key, head = why
        out.append({"key": f"{pid}|ddstreak|{season}|{key}", "id": int(pid), "name": name, "stat": "dd", "kind": "streak",
                    "headline": head, "detail": f"{name} has a double-double in each of his last {n} games played, through "
                    f"{info['last_date']}.", "sources": [{"label": "ESPN game log", "url": "https://www.espn.com/nba/"}],
                    "date": info["last_date"]})
    return out
