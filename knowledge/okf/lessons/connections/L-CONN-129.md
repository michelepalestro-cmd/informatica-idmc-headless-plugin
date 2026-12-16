---
type: "IDMC Lesson"
title: "Connector limits for documents in Azure storage: a Blob Storage V3 catalog source refuses the hosted runtime, and ADLS Gen2 document formats are Spark-only and need a hierarchical-namespace account"
description: "Microsoft Azure Blob Storage V3 reads Flat (delimited), Avro, Parquet and JSON, and also declares a binary formatter (the companion lesson on binary reads says how to check a connector's formats)."
tags: ["connections", "fact"]
x-idmc-id: "L-CONN-129"
x-idmc-kind: "FACT"
generated: {"by": "idmc-mp/kb", "at": "2026-10-26"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-26"}]
stale_after: "2027-02-23"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Connector limits for documents in Azure storage: a Blob Storage V3 catalog source refuses the hosted runtime, and ADLS Gen2 document formats are Spark-only and need a hierarchical-namespace account

Microsoft Azure Blob Storage V3 reads Flat (delimited), Avro, Parquet and JSON, and also declares a binary formatter (the companion lesson on binary reads says how to check a connector's formats). Its connection test passes on the Informatica Cloud Hosted Agent, but a catalog source on that connection refuses the hosted runtime (DISPATCH_REJECTED), so scan it on a Secure Agent. In the Microsoft Azure Data Lake Storage Gen2 connector metadata (cciMeta), the 'Claire' (intelligent structure, AtlanticParserRead) and 'Document' (DocumentParserRead, input type PDF) formats list supportedEngineTypes = spark only. They need an advanced-mode mapping and an advanced configuration (a Local one runs on the agent). ADLS Gen2 also needs a storage account with hierarchical namespace enabled: on a plain Blob account its connection test returns 403. To parse a PDF from plain Blob storage without Spark, land it on a Secure Agent with a File Ingestion task, then parse it with a Structure Parser in a standard mapping ([L-AGENT-104](../agent/L-AGENT-104.md)).

# Evidence

connector metadata read for both connectors; Blob V3 tested 200 on the hosted runtime, but its catalog scan was DISPATCH_REJECTED there; ADLS Gen2 tested 403 on an account without hierarchical namespace (2026-10-26)[^evidence]

[^evidence]: Field evidence
