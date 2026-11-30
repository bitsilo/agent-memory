"""Injectable time. Tests assert on relationships, which requires time to be a parameter."""

from __future__ import annotations

import datetime as dt

from . import timestamp


class Clock:
    def __init__(self, zone: dt.tzinfo | None = None):
        self.zone = zone

    def now(self) -> dt.datetime:
        return dt.datetime.now(dt.UTC).astimezone(self.zone)

    def timestamp(self) -> str:
        return timestamp.render(self.now(), self.zone)

    def stamp(self) -> str:
        return self.now().strftime("%Y%m%dT%H%M%S%f")


class FrozenClock(Clock):
    def __init__(self, moment: dt.datetime, zone: dt.tzinfo | None = None):
        super().__init__(zone or moment.tzinfo)
        self._moment = moment

    def now(self) -> dt.datetime:
        return self._moment.astimezone(self.zone)

    def advance(self, **delta: float) -> None:
        self._moment = self._moment + dt.timedelta(**delta)
