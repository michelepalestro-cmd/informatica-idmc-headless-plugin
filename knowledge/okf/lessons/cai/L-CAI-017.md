---
type: "IDMC Lesson"
title: "Rename a cloned process: the elements and attributes to change"
description: "In the cloned PROCESS file change `<types1:EntryId>`, `<types1:Name>`, `<types1:GUID>` and `<types1:DisplayName>` in the repository item, the `displayName=` and `name=` attributes of `<process>`, `PublishedContributionI…"
tags: ["cai", "recipe"]
x-idmc-id: "L-CAI-017"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-09-22"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-22"}]
stale_after: "2027-01-20"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Rename a cloned process: the elements and attributes to change

In the cloned PROCESS file change `<types1:EntryId>`, `<types1:Name>`, `<types1:GUID>` and `<types1:DisplayName>` in the repository item, the `displayName=` and `name=` attributes of `<process>`, `PublishedContributionId` (`project:/spi.<NAME>/<NAME>.pd.xml`), and any renamed output fields together with the `to=` bindings that write them. Recompute the hashes and import; the org mints its own object id for the new asset.

# Evidence

import SUCCESSFUL, checksumValid true, PROCESS count up by one (2026-09-22)[^evidence]

[^evidence]: Field evidence
