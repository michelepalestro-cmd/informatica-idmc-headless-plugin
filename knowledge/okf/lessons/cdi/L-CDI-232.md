---
type: "IDMC Lesson"
title: "Changing the model on a Structure Parser clears its field mapping and every link"
description: "Swapping the intelligent structure model of an existing Structure Parser (for example on a copied flow) removes its field mapping, its links and the Passthrough ticks; re-link, re-map FilePath and re-tick Passthrough af…"
tags: ["cdi", "gotcha"]
x-idmc-id: "L-CDI-232"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-07"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Changing the model on a Structure Parser clears its field mapping and every link

Swapping the intelligent structure model of an existing Structure Parser (for example on a copied flow) removes its field mapping, its links and the Passthrough ticks; re-link, re-map FilePath and re-tick Passthrough afterwards. Linking from a parser with several output groups opens a 'Select Output Group' dialog; dropping a new transformation onto an existing link keeps the group.

# Evidence

a copied flow lost its mapping and links when its model changed; re-linked and re-ticked, it ran[^evidence]

[^evidence]: Field evidence
