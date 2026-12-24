---
type: "IDMC Lesson"
title: "MDM ingress has a large fixed cost per job: 200,000 records took the same load step as 20,000"
description: "Load step 380 s for 20,000 records and 379 s for 200,000 (17 mapped columns, no match rules, cleaning done before MDM)."
tags: ["mdm", "perf", "592"]
x-idmc-id: "L-MDM-139"
x-idmc-kind: "PERF"
generated: {"by": "idmc-mp/kb", "at": "2026-12-24"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-12-24"}]
stale_after: "2027-04-23"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# MDM ingress has a large fixed cost per job: 200,000 records took the same load step as 20,000

Load step 380 s for 20,000 records and 379 s for 200,000 (17 mapped columns, no match rules, cleaning done before MDM). Whole job: 592 s (34 records a second) against 743 s (269 a second). Four jobs of 20,000 at the same time took 622 s together, 3.8 times one job. The agent needed seconds, so a bigger agent does not help. Load with few, large jobs; Informatica documents 25 to 50 million records a job and five ingress jobs at once per org. Untested: jobs of millions, and several large jobs at once.

# Evidence

Timed jobs in a trial org (2026-12-24)[^evidence]

[^evidence]: Field evidence
