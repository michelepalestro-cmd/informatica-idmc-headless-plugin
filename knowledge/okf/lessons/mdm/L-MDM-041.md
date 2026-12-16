---
type: "IDMC Lesson"
title: "The stock Person entity carries none of your domain fields until you extend it"
description: "The out-of-the-box Person business entity is SSN/DUNS-oriented."
tags: ["mdm", "gotcha"]
x-idmc-id: "L-MDM-041"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-07-08"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-07-08"}]
stale_after: "2026-11-05"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# The stock Person entity carries none of your domain fields until you extend it

The out-of-the-box Person business entity is SSN/DUNS-oriented. Extend the model with your own fields (in the Modeler, or by cloning an extended entity) before expecting domain attributes to land or survive.

# Evidence

stock Person entity with no domain fields and 0 domain records until extended (2026-07-08)[^evidence]

[^evidence]: Field evidence
