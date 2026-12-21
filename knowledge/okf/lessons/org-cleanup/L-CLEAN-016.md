---
type: "IDMC Lesson"
title: "Never delete platform content"
description: "Keep Add-On Bundles (FRS reports `delete:false` even for an admin, and tasks built on a bundle template break without it), the Default project and the system API policy, the CDGC home dashboard and widgets, the system c…"
tags: ["org-cleanup", "law"]
x-idmc-id: "L-CLEAN-016"
x-idmc-kind: "LAW"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-28"}]
stale_after: "2027-01-26"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Never delete platform content

Keep Add-On Bundles (FRS reports `delete:false` even for an admin, and tasks built on a bundle template break without it), the Default project and the system API policy, the CDGC home dashboard and widgets, the system classifications, policies and roles, the `CAI_Anonymous_<orgIdV3>` user, stock samples and utilities (`dsst__*`, `B2B_Gateway_*`, `infacore_*` DQ utilities that kept DQ mappings may reference), and the Reference360, Business360 and MultidomainMDM system content.

# Evidence

keep list of a full org cleanup (2026-09-28); utility dependency risk (2026-08-20)[^evidence]

[^evidence]: Field evidence
