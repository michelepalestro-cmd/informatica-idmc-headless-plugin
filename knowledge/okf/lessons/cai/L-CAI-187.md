---
type: "IDMC Lesson"
title: "Do not derive a CAI asset path from rep:Name: guide names differ from file names"
description: "A guide exported as `Explore/<project>/Guides/Secure Agent Monitor.GUIDE.xml` has `<types1:Name>Secure_Agent_Monitor</types1:Name>` (spaces replaced) and a matching contribution id `project:/sf.Secure_Agent_Monitor/...`."
tags: ["cai", "gotcha"]
x-idmc-id: "L-CAI-187"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Do not derive a CAI asset path from rep:Name: guide names differ from file names

A guide exported as `Explore/<project>/Guides/Secure Agent Monitor.GUIDE.xml` has `<types1:Name>Secure_Agent_Monitor</types1:Name>` (spaces replaced) and a matching contribution id `project:/sf.Secure_Agent_Monitor/...`. The file name and the v3 catalog path use the display name with spaces, and that is the form the publish asset path needs. Build asset paths from the v3 objects list or the package file names, never from the repository Name. Refines [L-CAI-003](../cai/L-CAI-003.md).

# Evidence

Public third-party code read 2026-11-19 (confidence medium: code only); not probed here[^evidence]

[^evidence]: Field evidence
