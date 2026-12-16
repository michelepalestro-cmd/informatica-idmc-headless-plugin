---
type: "IDMC Lesson"
title: "Create and run a Match and Merge job in the Business 360 Console"
description: "In the Business 360 Console (`https://<pod>-mdm.<domain>.informaticacloud.com/ui-config-app`): New..."
tags: ["mdm", "recipe"]
x-idmc-id: "L-MDM-036"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-07-09"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-07-09"}]
stale_after: "2026-11-06"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Create and run a Match and Merge job in the Business 360 Console

In the Business 360 Console (`https://<pod>-mdm.<domain>.informaticacloud.com/ui-config-app`): New... > Jobs > Match and Merge > Create; set the display name, Process Type Match and Merge, the business entity, the match model (for example a published baseline deduplication model) and Version Latest; Save ("saved successfully"), then Run ("job started successfully"). The stage graph reads Lock, Match, Merge, Index for Search, Group Potential Matches, Release. Automation needed a headed browser (xvfb); headless runs stalled.

# Evidence

a job ran to Success with the full stage graph (2026-07-09)[^evidence]

[^evidence]: Field evidence
