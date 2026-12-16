---
type: "IDMC Lesson"
title: "MDM SaaS UI asset traps: only searchable fields, no calculated Full Name, Email not searchable by default"
description: "The Search Layout picker lists only fields marked searchable; Full Name is calculated and never offered (use First Name + Last Name), and Email Address is not searchable by default on Person copies."
tags: ["mdm", "gotcha"]
x-idmc-id: "L-MDM-103"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# MDM SaaS UI asset traps: only searchable fields, no calculated Full Name, Email not searchable by default

The Search Layout picker lists only fields marked searchable; Full Name is calculated and never offered (use First Name + Last Name), and Email Address is not searchable by default on Person copies. A page Header needs a Highlighted Field. The Source Records tab on a golden record appears only after the Source Records component is dragged onto the View/Edit page; it is not included by default.

# Evidence

Public third-party code read 2026-11-19 (confidence medium: code only); not probed here[^evidence]

[^evidence]: Field evidence
