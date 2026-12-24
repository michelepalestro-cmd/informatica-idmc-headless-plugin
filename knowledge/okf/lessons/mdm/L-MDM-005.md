---
type: "IDMC Lesson"
title: "No public REST route publishes, deploys or authors a business entity: stop hunting"
description: "Six deploy shapes (`/business-entity/public/api/v1/{deploy,deployment,model/deploy,publish}`, `/mdm-config/api/v1/deploy`, `/data360/mdm/api/v1/deploy`) all return `404 CMN00005`, and twelve model-authoring host and pat…"
tags: ["mdm", "overturned", "404", "405"]
x-idmc-id: "L-MDM-005"
x-idmc-kind: "OVERTURNED"
generated: {"by": "idmc-mp/kb", "at": "2026-07-27"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-07-27"}]
stale_after: "2026-11-24"
status: "deprecated"
superseded_by: "/lessons/mdm/L-MDM-132.md"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# No public REST route publishes, deploys or authors a business entity: stop hunting

Six deploy shapes (`/business-entity/public/api/v1/{deploy,deployment,model/deploy,publish}`, `/mdm-config/api/v1/deploy`, `/data360/mdm/api/v1/deploy`) all return `404 CMN00005`, and twelve model-authoring host and path shapes (`.../model/businessEntity`, `/mdm-model/`, `/business-entity/{private,internal}/api/v1/businessEntities`, `/data360/businessentity/`, hosts `<pod>-mdm-model`, `<pod>-b360`, `<pod>-cs` and others) return 404 or NXDOMAIN, each matching its bogus twin, with no 405 anywhere. A uniform 404 without a 405 means the route does not exist. Holding the MDM Designer role and dozens of MDM privileges does not change that. Supersedes [L-MDM-063](../mdm/L-MDM-063.md).

# Evidence

sweep of 18 shapes with bogus twins (2026-07-26/27)[^evidence]

[^evidence]: Field evidence

# Replaces

* [L-MDM-063](../mdm/L-MDM-063.md)
