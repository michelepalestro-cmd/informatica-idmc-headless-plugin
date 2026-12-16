---
type: "IDMC Lesson"
title: "A designer first-publish regression (cpfPublish 500) was bypassed with the bulk publish REST"
description: "After a platform client build change, the Process Designer Publish button failed for never-published assets: `POST https://<pod>-cai.<domain>.informaticacloud.com/activevos-central/<orgIdV3>/app/florence-design/services…"
tags: ["cai", "overturned", "500"]
x-idmc-id: "L-CAI-013"
x-idmc-kind: "OVERTURNED"
generated: {"by": "idmc-mp/kb", "at": "2026-07-09"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-07-09"}]
stale_after: "2026-11-06"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A designer first-publish regression (cpfPublish 500) was bypassed with the bulk publish REST

After a platform client build change, the Process Designer Publish button failed for never-published assets: `POST https://<pod>-cai.<domain>.informaticacloud.com/activevos-central/<orgIdV3>/app/florence-design/services/JSON/cpfPublish` returned 500 (`publishErrorResponse`) for first publishes and 200 for republishes, the UI said "unexpected error when publishing", and assets stayed "Validation in progress..". `asset/v1/publish` still worked, so publish over REST and give Informatica support the asymmetry evidence and the client build stamp. Supersedes [L-CAI-099](../cai/L-CAI-099.md).

# Evidence

200 versus 500 on identical calls (2026-07-08); 4 processes published over REST (2026-07-09)[^evidence]

[^evidence]: Field evidence

# Replaces

* [L-CAI-099](../cai/L-CAI-099.md)
