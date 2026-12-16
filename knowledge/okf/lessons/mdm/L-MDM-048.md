---
type: "IDMC Lesson"
title: "Business 360 and Customer 360 app URLs, and how to automate them"
description: "On the `<pod>-mdm` host: Business 360 Console `/ui-config-app` (Modeler, Explore, My Jobs at `/ui-config-app/main/jobs`), Customer 360 `/ui-x360-app/app/c360/`, Multidomain MDM `/ui-x360-app/app/mde`, Product 360 `/p360…"
tags: ["mdm", "recipe"]
x-idmc-id: "L-MDM-048"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-07-07"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-07-07"}]
stale_after: "2026-11-04"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Business 360 and Customer 360 app URLs, and how to automate them

On the `<pod>-mdm` host: Business 360 Console `/ui-config-app` (Modeler, Explore, My Jobs at `/ui-config-app/main/jobs`), Customer 360 `/ui-x360-app/app/c360/`, Multidomain MDM `/ui-x360-app/app/mde`, Product 360 `/p360`, Supplier 360 `/s360`, Reference 360 `/rdm-ui/`. Log in on the identity host and let SSO carry over. Deep links such as `/explore/<id>` render empty when cold: navigate Explore > All Projects > the project instead. Grid rows are `role=row`, the kebab menu appears only on hover, and the console JWT lasts about 30 minutes, so log in fresh per script. Customer 360 search: `div[data-testid='mdm-bui-search-dropdown']`, `span#selected-entity`, `input[aria-label='Search input']`.

# Evidence

all apps loaded and selectors drove a search (2026-07-06/07)[^evidence]

[^evidence]: Field evidence
