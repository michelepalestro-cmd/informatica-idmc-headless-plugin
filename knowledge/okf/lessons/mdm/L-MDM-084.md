---
type: "IDMC Lesson"
title: "A repeat sign-up with the same name and address is correctly merged into the existing golden customer, but downstream CRM writes then land on the survivor while the new CRM contact stays orphaned"
description: "Match-and-merge folded re-registered people into their existing golden record, and their purchase then attached to the survivor's CRM record; the new sign-up's own CRM contact had no plan, so an agent querying CRM liste…"
tags: ["mdm", "gotcha"]
x-idmc-id: "L-MDM-084"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-11-10"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A repeat sign-up with the same name and address is correctly merged into the existing golden customer, but downstream CRM writes then land on the survivor while the new CRM contact stays orphaned

Match-and-merge folded re-registered people into their existing golden record, and their purchase then attached to the survivor's CRM record; the new sign-up's own CRM contact had no plan, so an agent querying CRM listed paying customers as open trials. A later write also overwrote the sign-up source tag with a sales channel, dropping contacts out of the agent's filter. Downstream systems must resolve identity through the golden id / cross-reference, not through their own per-sign-up record: merge or link the duplicate CRM contact when the master merges, and never reuse a tag or lineage field for a second meaning.

# Evidence

2 paid customers listed as open trials; 2 contacts lost their tag and were re-tagged; the duplicate-merge story itself passed as designed[^evidence]

[^evidence]: Field evidence
