# Localized frontmatter timestamps

## Goal

Memory frontmatter currently renders every date as a UTC instant ending in `Z`. A store owned
by a host in the East-8 zone should write and display `+08:00` instead: the same instant, spelled
in the writing host's local offset, so a human reading the file sees wall-clock time.

## Design

- One aware instant remains the only stored meaning of a date field.
- Rendering happens in the zone of the clock that writes the file. The clock carries that zone
  explicitly; the default clock adopts the host's local zone.
- A bare calendar day anchors at midnight in that zone instead of midnight UTC.
- Every comparison, validity check, recall filter and ordering keeps parsing the instant, so
  mixed offsets stay chronologically correct.
- Canonical rewrites localize the value into the target zone, which is how existing `Z` files
  migrate on the next write or Manage pass.
- UTC keeps its `Z` spelling so UTC stores and UTC test clocks are unchanged.

## Units

1. Update `docs/design/`: add the time-semantics contract and link it from the index.
2. Tests before code:
   - rendering preserves the offset carried by the instant; UTC still spells `Z`;
   - a bare day parses as midnight in an explicit zone;
   - a store whose clock sits at `+08:00` writes `+08:00` frontmatter;
   - canonical moves a UTC instant into the target zone without changing the instant;
   - Manage localizes a UTC file into the store's clock zone.
3. Code: clock zone injection, zone-aware render/parse/canonical, thread the zone through the
   record, placement, store and Manage call sites.
4. Index and TODO sweep; note the accepted cross-zone rewrite behaviour.

## Trade-off

A store shared by hosts in different zones rewrites date spellings when ownership moves. The
instant never changes, and local readability wins over a single global spelling.

## Verification

- Unit suite green; focused CLI smoke (`mem record`, then inspect frontmatter offset).
- Ruff and mypy clean.
