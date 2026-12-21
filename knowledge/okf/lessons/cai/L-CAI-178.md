---
type: "IDMC Lesson"
title: "util:resolveURN returns the URN itself when no mapping exists: detect it and fall back"
description: "In process XQuery, `util:resolveURN('<urn>')` returns the mapped value, or the URN string unchanged when the runtime has no mapping."
tags: ["cai", "recipe"]
x-idmc-id: "L-CAI-178"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# util:resolveURN returns the URN itself when no mapping exists: detect it and fall back

In process XQuery, `util:resolveURN('<urn>')` returns the mapped value, or the URN string unchanged when the runtime has no mapping. The working idiom is `let $v := util:resolveURN($urn) return if ($v = $urn) then <default> else $v`; `util:getOrganizationId()` gives the org id when no URN supplies it. Because an unmapped or misspelled URN silently yields its own name, a typo between the configuration sheet and the process (one guide documents `urn:ic:faultAlerts:falback:email` while the process reads `urn:ic:faultAlerts:fallback:email`) produces a literal URN as an email address or URL instead of an error. Log the resolved values at start.

# Evidence

Public third-party code read 2026-11-19 (confidence high: code plus its tests, change notes or live-check notes); not probed here[^evidence]

[^evidence]: Field evidence
