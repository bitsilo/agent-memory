# Time semantics

Every date field in a memory is one zone-aware instant. Files render that instant in the time
zone of the clock that wrote them: a store owned by a host in the East-8 zone spells the same
knowledge as `2026-11-30T20:15:00+08:00` that a UTC host spells as `2026-11-30T12:15:00Z`. The
offset is a spelling of the instant, never part of the knowledge.

A bare calendar day is midnight in the writing clock's zone. Validity, recall, evidence
ordering and every comparison run on the parsed instant, so files carrying different offsets
remain chronologically correct side by side.

Canonical rewriting localizes a date into the store's current zone, which is how files written
under one offset migrate when the store is next written or managed. A store shared by hosts in
different zones therefore rewrites the offset spelling as ownership moves; the instant is
preserved, and locally readable frontmatter is the intended trade.

The access log is the exception: internal usage telemetry stays in UTC, because string ordering
over that log must survive a host changing zones.
