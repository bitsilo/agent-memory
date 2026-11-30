"""Every date field is one aware instant; files spell it in the writing clock's zone."""

from __future__ import annotations

import datetime as dt

UTC_SUFFIX = "Z"
_OFFSET_ZERO = "+00:00"
_SECONDS_PER_DAY = 86400.0


def local_zone() -> dt.tzinfo:
    return dt.datetime.now().astimezone().tzinfo or dt.UTC


def parse(value: str, zone: dt.tzinfo | None = None) -> dt.datetime:
    text = str(value).strip()
    try:
        day = dt.date.fromisoformat(text)
    except ValueError:
        pass
    else:
        midnight = dt.datetime(day.year, day.month, day.day)
        return midnight.replace(tzinfo=zone) if zone else midnight.astimezone()
    moment = dt.datetime.fromisoformat(text)
    if moment.utcoffset() is None:
        raise ValueError(f"time zone missing: {text}")
    try:
        moment.astimezone(dt.UTC)
    except OverflowError as error:
        raise ValueError(f"date outside the supported range: {text}") from error
    return moment


def render(moment: dt.datetime, zone: dt.tzinfo | None = None) -> str:
    if moment.utcoffset() is None:
        raise ValueError("time zone missing")
    shown = moment if zone is None else moment.astimezone(zone)
    text = shown.replace(microsecond=0).isoformat()
    return text.replace(_OFFSET_ZERO, UTC_SUFFIX) if text.endswith(_OFFSET_ZERO) else text


def canonical(value: str, zone: dt.tzinfo | None = None) -> str:
    target = zone or local_zone()
    return render(parse(value, target), target)


def days_between(later: dt.datetime, earlier: dt.datetime) -> float:
    return (later - earlier).total_seconds() / _SECONDS_PER_DAY


def is_valid(value: str) -> bool:
    try:
        parse(value)
    except (ValueError, OverflowError):
        return False
    return True
