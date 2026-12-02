"""Leaderboards from Basketball-Reference: all-time career lists and per-franchise career lists.

Both are cached in SQLite for LEADERS_TTL_DAYS (Basketball-Reference updates overnight, and the daily build runs in
the morning, so a one-day cache matches the "through the last finished game" totals from ESPN). A fetch failure never
breaks the build: the lists just come back empty and those milestone flags don't show that day."""
import json
import logging
import re

from . import config
from .net import NotFound, SourceError
from .rules import norm_name
from .sources import bbref

log = logging.getLogger("nba")
BASE = bbref.BASE

# our stat key -> Basketball-Reference leaders-page stat code (all-time pages) / team-page block id
ALLTIME_CODE = {"pts": "pts", "fgm": "fg", "fg3m": "fg3", "ftm": "ft", "reb": "trb", "ast": "ast",
                "stl": "stl", "blk": "blk", "gp": "g"}
TEAM_BLOCK = ALLTIME_CODE            # the team page uses the same codes (leaders_pts, leaders_fg3, ...)
BBREF_TEAM = {"BKN": "BRK", "CHA": "CHO", "PHX": "PHO"}   # ESPN abbreviation -> Basketball-Reference's
ALLTIME_ROWS = 40                    # how deep to keep each all-time list

ROW = re.compile(r"<tr><td>\d+\.?</td><td>(?P<who>.*?)</td><td>(?P<val>[\d,]+)</td></tr>", re.S)
BLOCK = re.compile(r'<div id="leaders_(?P<code>[a-z0-9_]+)"[^>]*>(?P<body>.*?)</div>\s*<button', re.S)
ITEM = re.compile(r'<span class="who">(?P<who>.*?)</span>\s*<span class="value">\s*(?P<val>[\d,]+)\s*</span>', re.S)


def _name(fragment: str) -> str:
    return bbref._clean(fragment).rstrip("*").strip()


def parse_alltime(page: str, limit: int = ALLTIME_ROWS) -> list[dict]:
    """/leaders/<stat>_career.html -> [{name, total, active}] highest first. Active players are bold there."""
    out = []
    for m in ROW.finditer(page):
        who = m.group("who")
        out.append({"name": _name(who), "total": int(m.group("val").replace(",", "")),
                    "active": "<strong>" in who})
        if len(out) >= limit:
            break
    return out


def parse_team(page: str) -> dict[str, list[dict]]:
    """/teams/<ABBR>/leaders_career.html -> {stat code: [{name, total}]} (the top 10 of each block)."""
    out = {}
    for b in BLOCK.finditer(page):
        out[b.group("code")] = [{"name": _name(i.group("who")), "total": int(i.group("val").replace(",", ""))}
                                for i in ITEM.finditer(b.group("body"))]
    return out


def _cached(conn, key: str, loader):
    row = conn.execute("SELECT fetched, json FROM leaders_cache WHERE key=?", (key,)).fetchone()
    if row and bbref._age_days(row["fetched"]) < config.LEADERS_TTL_DAYS:
        return json.loads(row["json"])
    try:
        data = loader()
    except (SourceError, NotFound) as e:
        log.warning("leaders %s unavailable: %s", key, e)
        return json.loads(row["json"]) if row else None   # a stale list beats none
    conn.execute("INSERT OR REPLACE INTO leaders_cache VALUES(?,?,?)", (key, bbref._now(), json.dumps(data)))
    conn.commit()
    return data


def alltime(conn, stat: str) -> dict | None:
    """-> {"label", "url", "rows": [{name, total, active}]} for one stat, or None when unavailable."""
    code = ALLTIME_CODE[stat]
    path = f"/leaders/{code}_career.html"
    if not config.BBREF_ENABLED:
        return None
    rows = _cached(conn, f"all:{code}", lambda: parse_alltime(bbref._fetch(path)))
    return {"url": BASE + path, "rows": rows} if rows else None


def franchise(conn, abbr: str) -> dict | None:
    """-> {"url", "stats": {our stat: [{name, total}]}} for one team's career leaders, or None."""
    if not config.BBREF_ENABLED:
        return None
    code = BBREF_TEAM.get(abbr, abbr)
    path = f"/teams/{code}/leaders_career.html"
    blocks = _cached(conn, f"team:{code}", lambda: parse_team(bbref._fetch(path)))
    if not blocks:
        return None
    return {"url": BASE + path,
            "stats": {stat: blocks[c] for stat, c in TEAM_BLOCK.items() if c in blocks}}


def key(name: str) -> str:
    return norm_name(name)
