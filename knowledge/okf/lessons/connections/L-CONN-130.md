---
type: "IDMC Lesson"
title: "Azure Blob Storage V3 and ADLS Gen2 both declare a binary read format with no engine restriction; only their Claire and Document formats are Spark-only"
description: "Read a connector's formats from `GET <serverUrl>/api/v2/connector/metadata?connectorName=<name>` (L-CONN-016): each formatter in `cciMeta` lists its `supportedEngineTypes`."
tags: ["connections", "fact"]
x-idmc-id: "L-CONN-130"
x-idmc-kind: "FACT"
generated: {"by": "idmc-mp/kb", "at": "2026-10-26"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-26"}]
stale_after: "2027-02-23"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Azure Blob Storage V3 and ADLS Gen2 both declare a binary read format with no engine restriction; only their Claire and Document formats are Spark-only

Read a connector's formats from `GET <serverUrl>/api/v2/connector/metadata?connectorName=<name>` ([L-CONN-016](../connections/L-CONN-016.md)): each formatter in `cciMeta` lists its `supportedEngineTypes`. For Microsoft Azure Blob Storage V3, Flat, Avro, Parquet and JSON list cloud_native and spark, and a `binary` formatter lists no engine. Microsoft Azure Data Lake Storage Gen2 has the same plus ORC and Delta, a `Binary` formatter (the guide's default 'None' format, which 'reads files in binary format'), and 'Claire' (AtlanticParserRead) and 'Document' (DocumentParserRead), which list spark only. 'Blob V3 reads only flat, Avro, Parquet and JSON' is therefore incomplete when you design a document read. A binary read feeding a Structure Parser in BUFFER mode ([L-CDI-244](../cdi/L-CDI-244.md)) is the candidate route to parse a document in object storage with no copy step and no Spark. It has not been run yet; the routes that ran used a File Ingestion copy and a flat-file read. Check your own store's connector the same way before you choose.

# Evidence

Connector metadata read for both connectors; the binary formatters carry an empty supportedEngineTypes; the binary-to-BUFFER probe was planned but not run (2026-10-26)[^evidence]

[^evidence]: Field evidence
