---
type: "IDMC Lesson"
title: "Enroll REST APIs into a MuleSoft Flex Gateway headless through the Anypoint API Manager API: create the instance, then deploy it by PATCH on the xapi base"
description: "Use this to put a governed front door on APIs that sit next to IDMC, such as CAI processes, reverse-ETL activation services or system APIs."
tags: ["environment-ops", "recipe", "400"]
x-idmc-id: "L-ENV-089"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-08-22"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-08-22"}]
stale_after: "2026-12-20"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Enroll REST APIs into a MuleSoft Flex Gateway headless through the Anypoint API Manager API: create the instance, then deploy it by PATCH on the xapi base

Use this to put a governed front door on APIs that sit next to IDMC, such as CAI processes, reverse-ETL activation services or system APIs. Auth: a Connected App using client credentials with the scopes View Organization/Environment, API Manager Manage API Configuration and Manage Policies, and Exchange Contributor; supply its secret at run time from the environment or a 0600 file, never in a script ([L-METHOD-001](../claude-method/L-METHOD-001.md)). (1) Publish the spec to Exchange with `POST /exchange/api/v2/assets` as multipart/form-data including a real OAS file part (classifier oas); a metadata-only POST returns 400 'Could not determine asset type', and specs generated as OpenAPI 3.1 were converted down to 3.0 before upload. (2) Create the API instance with `POST /apimanager/api/v1/organizations/<anypoint-org>/environments/<env>/apis` and the body `{technology:'flexGateway', endpoint:{deploymentType:'HY', isCloudHub:null, type:'rest', uri:'<backend-url>', proxyUri:'http://0.0.0.0:8081/<path>'}, spec:{groupId, assetId, version:'1.0.0'}, instanceLabel}`: the isCloudHub key must be present with the value null (isCloudHub:false and muleVersion4OrAbove are rejected). (3) Add the upstream (`POST .../apis/<id>/upstreams`), then PATCH the routing. (4) Deploy: there is no `POST .../apis/<id>/deployments` (404); deployment is an embedded field, set with `PATCH /apimanager/xapi/v1/organizations/<anypoint-org>/environments/<env>/apis/<id>` and `{'deployment':{'targetId':'<flex-target-id>','type':'HY','gatewayVersion':'<ver>', plus the target metadata}}`. The same PATCH on the /apimanager/api/v1 base returns 200 but does nothing: deployment stays null and the status stays unregistered. (5) Read the instance back after every write: healthy means status 'active' plus a populated deployment object (endpointUri:null is cosmetic). Relabel with PATCH {'instanceLabel':'...'} on either base, and give every instance a unique proxy path (a /<resource>s path collided with /<resource>). Only HTTP surfaces can be enrolled: database wire protocols, workers without an HTTP port and the gateway or edge proxy itself cannot.

# Evidence

17 of 17 instances active with a populated deployment after the xapi PATCH; an earlier batch PATCHed on the api/v1 base answered 200 but stayed unregistered with deployment null; client-id enforcement (401 without credentials, 200 with an approved client application) and rate limiting proven on 5 governed routes (2026-08-17 to 2026-08-22)[^evidence]

[^evidence]: Field evidence
