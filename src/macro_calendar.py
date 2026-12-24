"""US macro release dates the market brain plans around — published, not guessed.

Copied from the two official schedules on 2026-12-24:

* rate decisions: federalreserve.gov/monetarypolicy/fomccalendars.htm. The
  statement is released at 14:00 Eastern on a meeting's second day. The Fed
  calls the 2027 dates tentative until the meeting before confirms them.
* consumer prices and jobs: bls.gov/schedule/news_release/{cpi,empsit}.htm,
  08:30 Eastern.

A static table costs no request and cannot fail at 08:29. Its limit is stated
rather than hidden: past :data:`COVERED_UNTIL` the calendar is UNKNOWN, never
"no events". Nothing on the money path reads this module.
"""
from __future__ import annotations

import datetime as _dt
from typing import Any, Dict, List, Tuple

_UTC = _dt.timezone.utc

FOMC = ("2027-01-27", "2027-03-17", "2027-04-28", "2027-06-09", "2027-07-28",
        "2027-09-15", "2027-10-27", "2027-11-17")
CPI = ("2027-01-13", "2027-02-11", "2027-03-10", "2027-04-13", "2027-05-12",
       "2027-06-10", "2027-07-14", "2027-08-11", "2027-09-14", "2027-10-14",
       "2027-11-10", "2027-12-10")
JOBS = ("2027-01-08", "2027-02-05", "2027-03-05", "2027-04-02", "2027-05-07",
        "2027-06-04", "2027-07-02", "2027-08-06", "2027-09-03", "2027-10-08",
        "2027-11-05", "2027-12-03")

_SERIES: Tuple[Tuple[str, str, Tuple[str, ...], Tuple[int, int]], ...] = (
    ("fomc", "US rate decision", FOMC, (14, 0)),
    ("cpi", "US consumer prices (CPI)", CPI, (8, 30)),
    ("jobs", "US jobs report", JOBS, (8, 30)),
)

COVERED_FROM = _dt.datetime(2026, 12, 24, tzinfo=_UTC).timestamp()
COVERED_UNTIL = _dt.datetime(2027, 12, 11, tzinfo=_UTC).timestamp()


def _nth_sunday(year: int, month: int, n: int) -> _dt.date:
    first = _dt.date(year, month, 1)
    return first + _dt.timedelta(days=(6 - first.weekday()) % 7 + 7 * (n - 1))


def eastern_to_ts(day: str, hour: int, minute: int) -> float:
    """Eastern wall time to epoch. US rule, so no tzdata package is needed."""
    d = _dt.date.fromisoformat(day)
    summer = _nth_sunday(d.year, 3, 2) <= d < _nth_sunday(d.year, 11, 1)
    off = _dt.timezone(_dt.timedelta(hours=-4 if summer else -5))
    return _dt.datetime(d.year, d.month, d.day, hour, minute, tzinfo=off).timestamp()


def all_events() -> List[Dict[str, Any]]:
    out = [{"id": f"{kind}:{day}", "kind": kind, "title": title,
            "at": eastern_to_ts(day, *hm)}
           for kind, title, days, hm in _SERIES for day in days]
    return sorted(out, key=lambda e: e["at"])


def window(now: float, *, back_h: float, ahead_h: float) -> Dict[str, Any]:
    """Releases in ``[now - back_h, now + ahead_h]``, and whether that is knowable."""
    lo, hi = now - back_h * 3600.0, now + ahead_h * 3600.0
    readable = lo >= COVERED_FROM - 86400.0 and hi <= COVERED_UNTIL
    return {
        "readable": readable,
        "reason": None if readable else "part of this window is outside the stored "
                                        "schedules: treat as UNKNOWN, not as no events",
        "events": [dict(e, hours_from_now=round((e["at"] - now) / 3600.0, 2))
                   for e in all_events() if lo <= e["at"] <= hi],
    }
