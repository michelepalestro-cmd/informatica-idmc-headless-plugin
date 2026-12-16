---
type: "IDMC Lesson"
title: "Elastic runtime environment config is public v3: ClusterConfig and RuntimeEnvironment/<rteId>/Cluster"
description: "Vendor docs: `GET|POST <baseApiUrl>/public/core/v3/ClusterConfig[/<configId>]` (INFA-SESSION-ID; PUT `/ClusterConfig/<configId>` to update) returns id, orgId, infaManaged, clusterName, cloudPlatform, region, subnets, ha…"
tags: ["agent", "route"]
x-idmc-id: "L-AGENT-141"
x-idmc-kind: "ROUTE"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Elastic runtime environment config is public v3: ClusterConfig and RuntimeEnvironment/<rteId>/Cluster

Vendor docs: `GET|POST <baseApiUrl>/public/core/v3/ClusterConfig[/<configId>]` (INFA-SESSION-ID; PUT `/ClusterConfig/<configId>` to update) returns id, orgId, infaManaged, clusterName, cloudPlatform, region, subnets, haEnabled, master/worker instance types, min/maxWorkerNodes, workerNodeIdleTimeout (minutes), workerNodeVolumeSize, master/workerNodeIAMRole, systemDiskConfig and dataDisksConfig (escaped JSON strings). Association: `GET /public/core/v3/RuntimeEnvironment/<rteId>/Cluster` -> {rteId, clusterId, namespace, createdBy}; associate with `/RuntimeEnvironment/<rteId>/Cluster/<clusterId>` body {namespace}. Supplementary-file spec: GET/POST `<base>/api/v3/RuntimeEnvironment/<rteId>/ElasticConfig` {specification}; POST specification:null clears it. This is the elastic (Kubernetes) RTE; the Local on-agent Spark config still goes through clustermanager validation plus an FRS ATS_CLUSTER document.

# Evidence

Public third-party code read 2026-11-19 (confidence medium: code or a guide); not probed here[^evidence]

[^evidence]: Field evidence
