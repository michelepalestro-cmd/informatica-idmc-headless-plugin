---
type: "IDMC Lesson"
title: "Elastic RTE images and container-image tokens need the k8s privileges; AIS_007, AIS_013, AIS_014"
description: "List images: `GET <baseApiUrl>/public/core/v3/ais/RuntimeApplicationImage?runtimeEnvironmentId=<rteId>&includeAllImageStates=true` returns appSpecName/Version, imageName/Version, imageRepositoryPath, imageState (e.g."
tags: ["agent", "route", "400", "403", "AIS_007", "AIS_013", "AIS_014"]
x-idmc-id: "L-AGENT-142"
x-idmc-kind: "ROUTE"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Elastic RTE images and container-image tokens need the k8s privileges; AIS_007, AIS_013, AIS_014

List images: `GET <baseApiUrl>/public/core/v3/ais/RuntimeApplicationImage?runtimeEnvironmentId=<rteId>&includeAllImageStates=true` returns appSpecName/Version, imageName/Version, imageRepositoryPath, imageState (e.g. IMAGE_BAKE_COMPLETE), helmChartPath (the doc's example omits `/ais`; the URI table includes it). Tokens for pulling images: `GET /public/core/v3/containerimagetoken/create` (new token), `GET /public/core/v3/containerImageToken` (list), `DELETE /public/core/v3/containerImageToken/revoke/<tokenId>`. Missing privilege answers 403 AIS_007 ('view.k8s.agent.config' / 'get.k8s.repository.token' required, the Kubernetes DevOps role); revoking twice answers 400 AIS_014 'already revoked'. Treat the token as a secret.

# Evidence

Public third-party code read 2026-11-19 (confidence medium: code or a guide); not probed here[^evidence]

[^evidence]: Field evidence
