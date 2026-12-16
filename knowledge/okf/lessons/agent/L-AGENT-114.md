---
type: "IDMC Lesson"
title: "Create a Local (on-agent) Spark advanced configuration headless: clustermanager validation, then an FRS ATS_CLUSTER document"
description: "Advanced-mode (Spark) mappings and Spark-only connector formats need an advanced configuration."
tags: ["agent", "recipe", "CMN_001"]
x-idmc-id: "L-AGENT-114"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-10-26"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-26"}]
stale_after: "2027-02-23"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Create a Local (on-agent) Spark advanced configuration headless: clustermanager validation, then an FRS ATS_CLUSTER document

Advanced-mode (Spark) mappings and Spark-only connector formats need an advanced configuration. With the cloud platform 'Local', Spark runs on the Secure Agent host, so no cloud cluster is needed. Validate with `POST https://<pod>-ias.<domain>.informaticacloud.com/clustermanager/api/v1/clusterconfig/validation`, body {"clusterConfig": {"name", "cloud_type": "LOCAL", "stagingLocation": "file:///<dir>", "logLocation": "file:///<dir>", ...}, "rteId": "<runtime FRS id>"}. Save with `POST https://<pod>.<domain>.informaticacloud.com/frs/api/v1/Spaces('SYS')/Documents`, documentType ATS_CLUSTER, with the configuration JSON in nativeData.documentBlob. Prerequisite: the agent's 'Data Integration - Elastic' service (Elastic Server) must be RUNNING. Enable it with the selections PUT ([L-CAI-066](../cai/L-CAI-066.md)); it pulls in storage connectors too ([L-AGENT-040](../agent/L-AGENT-040.md)). The older `/cis/api/v1/*` paths answer CMN_001 and are a dead end. In the UI the form is Administrator > Advanced Clusters (main/advancedCluster), with the cloud platforms AWS, GCP, Azure, Self-Service Cluster and Local. Capture the form's Validate and Save calls once to get the full clusterConfig keys for your release.

# Evidence

the Administrator form's Validate and Save calls captured, then a configuration validated and saved against a Linux Secure Agent runtime (2026-10-26)[^evidence]

[^evidence]: Field evidence
