---
type: "IDMC Lesson"
title: "The modern CAI designer lives under /aiUI and needs a headed browser for automation"
description: "ActiveVOS Central is deprecated; the designer is `https://<pod>.<domain>.informaticacloud.com/aiUI/products/applicationIntegration/main/Explore`, a nested SPA that rendered blank headless with a saved storage state."
tags: ["cai", "gotcha"]
x-idmc-id: "L-CAI-029"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-07-09"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-07-09"}]
stale_after: "2026-11-06"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# The modern CAI designer lives under /aiUI and needs a headed browser for automation

ActiveVOS Central is deprecated; the designer is `https://<pod>.<domain>.informaticacloud.com/aiUI/products/applicationIntegration/main/Explore`, a nested SPA that rendered blank headless with a saved storage state. For a UI fallback use a fresh login and a headed browser (xvfb on servers), dismiss the service-switcher modal first, work inside the frame whose URL contains `bpmui-cai-app`, and pick the exact "Publish" button (not "Publish to API Center"). Make any UI driver idempotent by checking the publication status over REST first.

# Evidence

blank headless render (2026-07-07); UI publish driver built and exercised (2026-07-09)[^evidence]

[^evidence]: Field evidence
