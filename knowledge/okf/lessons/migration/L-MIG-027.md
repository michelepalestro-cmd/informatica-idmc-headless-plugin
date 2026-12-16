---
type: "IDMC Lesson"
title: "Rebinding a cloned mapping to a new connection type needs that connection's package entry"
description: "To rebind an exported mapping to a different connection type, the package needs that connection's `SYS/<conn>.Connection.zip`, which a pure clone only has if some mapping already uses it; if none does, author one seed m…"
tags: ["migration", "wall"]
x-idmc-id: "L-MIG-027"
x-idmc-kind: "WALL"
generated: {"by": "idmc-mp/kb", "at": "2026-07-06"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-07-06"}]
stale_after: "2026-11-03"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Rebinding a cloned mapping to a new connection type needs that connection's package entry

To rebind an exported mapping to a different connection type, the package needs that connection's `SYS/<conn>.Connection.zip`, which a pure clone only has if some mapping already uses it; if none does, author one seed mapping with that source or target and clone from it. Generated packages carry their own `/SYS` connection entries, which probably removes this limit for synthesized mappings (untested for a new connector type).

# Evidence

export inspection: no mapping used the needed connection type (2026-07-06)[^evidence]

[^evidence]: Field evidence
