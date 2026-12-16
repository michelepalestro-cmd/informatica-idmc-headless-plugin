---
type: "IDMC Lesson"
title: "Creating a Marketplace delivery template is UI-only: automate it in a headed browser"
description: "Every REST verb on template creation returned 405."
tags: ["cdgc", "wall"]
x-idmc-id: "L-CDGC-096"
x-idmc-kind: "WALL"
generated: {"by": "idmc-mp/kb", "at": "2026-07-25"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-07-25"}]
stale_after: "2026-11-22"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Creating a Marketplace delivery template is UI-only: automate it in a headed browser

Every REST verb on template creation returned 405. The Marketplace app (`https://cdmp-app.<domain>.informaticacloud.com/`, reached by SSO after login) stalls headless because its bootstrap makes cross-origin calls, so drive it in a headed browser (xvfb on servers). In Setup > Delivery the dropdowns are react-select (options match `[class*='-option']`; `role=option` belongs to a background grid, and Escape closes the modal), and fields carry `data-testid` values such as `field_deliveryType`, `field_deliveryFormatIds` and `field_deliveryMethodIds`.

# Evidence

Template created by browser automation and an order fulfilled through it (2026-07-09)[^evidence]

[^evidence]: Field evidence
