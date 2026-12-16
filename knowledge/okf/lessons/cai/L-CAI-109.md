---
type: "IDMC Lesson"
title: "Enabling the Process Server on a Secure Agent is a UI-only Administrator toggle"
description: "All July REST attempts to enable agent services failed or were router artifacts."
tags: ["cai", "wall"]
x-idmc-id: "L-CAI-109"
x-idmc-kind: "WALL"
generated: {"by": "idmc-mp/kb", "at": "2026-09-22"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-22"}]
stale_after: "2027-01-20"
status: "deprecated"
superseded_by: "/lessons/cai/L-CAI-066.md"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Enabling the Process Server on a Secure Agent is a UI-only Administrator toggle

All July REST attempts to enable agent services failed or were router artifacts. The runtime-environment selections GET/PUT with `IDS-SESSION-ID` now changes service selections headless. Was believed 2026-07-09 to 2026-09-27; overturned by [L-CAI-066](../cai/L-CAI-066.md).

# Evidence

403 APP_13401, 500 CMN_001, silent no-op (2026-07-09)[^evidence]

[^evidence]: Field evidence
