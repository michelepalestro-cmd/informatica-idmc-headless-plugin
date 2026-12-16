---
type: "IDMC Lesson"
title: "Prove every verifier can fail, and read the summary instead of the exit code"
description: "Inject a known fault for each check and confirm it goes red: a parity checker that greps for FAIL while the tool prints DRIFT or MISSING never fails, and one that treats \"did not run\" as a skip hides outages."
tags: ["claude-method", "law"]
x-idmc-id: "L-METHOD-047"
x-idmc-kind: "LAW"
generated: {"by": "idmc-mp/kb", "at": "2026-07-07"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Prove every verifier can fail, and read the summary instead of the exit code

Inject a known fault for each check and confirm it goes red: a parity checker that greps for FAIL while the tool prints DRIFT or MISSING never fails, and one that treats "did not run" as a skip hides outages. Do not trust a driver that exits 0 regardless: read its summary line (for example `99/114; residue=0`) and trace every non-green to harness causes or real defects. Reconcile the discovered inventory (files, specs, lanes) against what actually executed, so a green aggregate cannot silently skip a suite.

# Evidence

Fault injection: all-missing gave ok:false f=4, partial drift gave f=2[^evidence]

[^evidence]: Field evidence
