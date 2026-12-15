---
type: unit
unit-type: team
member-of: "[[Operations]]"
contributes-to: "[[Order to Delivery]]"
created_at: "2026-10-10"
---

Supply Chain is [[Wen Zhao]]'s two-seat team — one of them, the Supplier Quality Engineer,
is still open ([[NA1]]). It sources components, negotiates with the enclosure and
power-module suppliers, and tracks lead times. A **plain team**.

Its longest lead item is enclosure tooling: an injection mold takes about fourteen weeks,
longer than one PI of the [[Charger ART]]. Supply Chain is not part of the ART and does not
attend PI planning — it learns about new enclosure variants when the first drawings arrive.

## In context

```dwsd.units id=units
mode: infer
around: self
radius: { up: 1, down: inf }
```

> [!NOTE]
> **Modeling note.** `unit-type: team`, no `flightlevel`. The open seat is modeled as the
> vacancy [[NA1]].
