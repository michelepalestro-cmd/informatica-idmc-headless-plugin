---
type: "IDMC Lesson"
title: "MDM SaaS objects that cannot be undone: source-system internal ids, predefined assets, custom entities, saved match rules"
description: "A source system's Internal ID (auto-derived from the display name) is locked at Create and cannot be renamed or deleted."
tags: ["mdm", "fact"]
x-idmc-id: "L-MDM-099"
x-idmc-kind: "FACT"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# MDM SaaS objects that cannot be undone: source-system internal ids, predefined assets, custom entities, saved match rules

A source system's Internal ID (auto-derived from the display name) is locked at Create and cannot be renamed or deleted. Predefined c360.person, the person.ruleset1 match model and the Default and Informatica Customer 360 source systems cannot be deleted, and custom entities created in error cannot be deleted either. Once a Directed AI match rule is saved, Match Strategy and Match Criterion are locked: delete and recreate it. Custom field-group internal IDs are fixed at creation; deleting a field group after load drops its data.

# Evidence

Public third-party code read 2026-11-19 (confidence medium: code only); not probed here[^evidence]

[^evidence]: Field evidence
