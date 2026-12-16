---
type: "IDMC Lesson"
title: "Check the parent org before concluding that a sub-org lacks an entitlement"
description: "Sub-orgs can use capabilities allocated by the parent."
tags: ["auth", "law"]
x-idmc-id: "L-AUTH-051"
x-idmc-kind: "LAW"
generated: {"by": "idmc-mp/kb", "at": "2026-07-26"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-07-26"}]
stale_after: "2026-11-23"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Check the parent org before concluding that a sub-org lacks an entitlement

Sub-orgs can use capabilities allocated by the parent. One sub-org showed a single engine and no licence reads over REST while its parent ran 22 engines; enabling the services on the sub-org's own agent delivered all 22, an assignment rather than a purchase. Licence allocation to sub-orgs is a UI step (the parent's Administrator > Sub-Organizations > Licenses), a sub-org's runtime environments can be inherited from the parent and show zero agents, and trial or embedded sub-orgs were reported to accrue zero billed IPU while their jobs succeeded.

# Evidence

Parent listed 22 sub-orgs; the sub-org agent went from 1 to 22 engines (2026-07-26); 0 billed IPU on a sub-org whose runs succeeded (2026-07-04)[^evidence]

[^evidence]: Field evidence
