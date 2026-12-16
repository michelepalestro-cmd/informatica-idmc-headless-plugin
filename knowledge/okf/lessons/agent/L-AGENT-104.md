---
type: "IDMC Lesson"
title: "A Structure Parser (CLAIRE document parsing) does not run on the Informatica Cloud Hosted Agent"
description: "A mapping task with a Structure Parser transformation that uses a CLAIRE intelligent structure model fails on the hosted runtime with \"Cannot get object class for ..."
tags: ["agent", "wall"]
x-idmc-id: "L-AGENT-104"
x-idmc-kind: "WALL"
generated: {"by": "idmc-mp/kb", "at": "2026-10-16"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-16"}]
stale_after: "2027-02-13"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A Structure Parser (CLAIRE document parsing) does not run on the Informatica Cloud Hosted Agent

A mapping task with a Structure Parser transformation that uses a CLAIRE intelligent structure model fails on the hosted runtime with "Cannot get object class for ... structurediscovery/runtime/StructureDiscoveryPlugin": the hosted Data Integration Server has no structure-discovery plugin. The same task, rebound to a Linux Secure Agent (whose DIS carries the pmstructurediscovery jars), parsed the documents. Rebind only the parser tasks (v2 mttask runtimeEnvironmentId) and leave the rest of the pipeline on the hosted runtime; give that agent's DTM enough heap for large documents ([L-AGENT-056](../agent/L-AGENT-056.md)).

# Evidence

Both parser tasks failed on the hosted runtime and succeeded on a Secure Agent (29 lines and 1 form parsed), 2026-10-16[^evidence]

[^evidence]: Field evidence
