---
type: "IDMC Lesson"
title: "Selections carry dependencies: enabling one service switches on others"
description: "Each selection lists `productDependencies` and `connectorDependencies`, and enabling it enables them: Data Quality pulls in the Amazon S3 v2, Google Cloud Storage V2 and Microsoft Azure Data Lake Storage Gen2 connectors…"
tags: ["agent", "gotcha"]
x-idmc-id: "L-AGENT-040"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-28"}]
stale_after: "2027-01-26"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Selections carry dependencies: enabling one service switches on others

Each selection lists `productDependencies` and `connectorDependencies`, and enabling it enables them: Data Quality pulls in the Amazon S3 v2, Google Cloud Storage V2 and Microsoft Azure Data Lake Storage Gen2 connectors; Data Governance and Catalog pulls in Data Integration, Data Quality and the Amazon Redshift v2, JDBCV2 and Snowflake Data Cloud connectors; Data Integration - Elastic pulls in the storage connectors plus Hadoop Files V2; B2B Gateway pulls in AS2 and the FTP/SFTP/FTPS/EDI connectors; Data Masking pulls in JDBC_IC. `Platform` is mandatory and not visible. The service list seen: Platform, Data Integration, Data Integration - Elastic, Application Integration, Mass Ingestion-Files, Mass Ingestion-Streaming, Mass Ingestion-Databases, Integration Hub, B2B Gateway, Data Quality, Data Masking, Data Governance and Catalog, Industry Solutions, Data Access Management Proxy, Data Access Management Agent, Python Integration, Metadata Platform Service; additional services: Self-hosted Git Repo, EDC Integration, Secret Manager.

# Evidence

Selections JSON before/after snapshots on one org (2026-09-28/29); S3 v2 and ADLS Gen2 arrived as DQ dependencies[^evidence]

[^evidence]: Field evidence
