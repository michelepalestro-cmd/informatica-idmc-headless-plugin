---
type: "IDMC Lesson"
title: "The reserved 'Informatica Cloud Hosted Agent' runtime cannot be created in an org that lacks it"
description: "Tasks and connections bound to the hosted runtime environment fail to import into an org that does not have one, and the name is reserved (REPO_38210), so you cannot create it."
tags: ["connections", "gotcha", "REPO_38210"]
x-idmc-id: "L-CONN-024"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-28"}]
stale_after: "2027-01-26"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# The reserved 'Informatica Cloud Hosted Agent' runtime cannot be created in an org that lacks it

Tasks and connections bound to the hosted runtime environment fail to import into an org that does not have one, and the name is reserved (REPO_38210), so you cannot create it. Remap those objects to your own runtime environment inside the package (the inner files, the `exportMetadata.v2.json` entry and every `objectRefs` list) or at import. The remapped Salesforce tasks then ran on the self-hosted agent.

# Evidence

Import SUCCESSFUL after the remap (2026-09-28)[^evidence]

[^evidence]: Field evidence
