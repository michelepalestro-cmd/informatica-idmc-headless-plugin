---
type: "IDMC Lesson"
title: "In an advanced-mode (Spark) mapping, CLAIRE could not read a PDF set up in the designer: the Discover Structure model picker never enables Select"
description: "Take an advanced-mode mapping whose source is a data-lake connection with the Document or CLAIRE format."
tags: ["cdi", "wall"]
x-idmc-id: "L-CDI-276"
x-idmc-kind: "WALL"
generated: {"by": "idmc-mp/kb", "at": "2026-10-26"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-26"}]
stale_after: "2027-02-23"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# In an advanced-mode (Spark) mapping, CLAIRE could not read a PDF set up in the designer: the Discover Structure model picker never enables Select

Take an advanced-mode mapping whose source is a data-lake connection with the Document or CLAIRE format. The 'Discover Structure' step lists the PDF model, but its Select button never becomes enabled, so the source cannot be finished in the designer. Treat CLAIRE parsing of PDFs in advanced mode as blocked in the UI. The working path is a standard mapping on a Secure Agent, with a Structure Parser over a file on the agent ([L-AGENT-104](../agent/L-AGENT-104.md), and the flat-file PDF read). For headless generation: an advanced mapping exports as an AtScaleDTemplate document (documentType AT_SCALE_MAPPING) with the annotation mapping_type = CDIE, and the Document format outputs the ports Text, FilePath, FileType and FileName.

# Evidence

an empty advanced-mode mapping created and exported to read its markers; its source set up with the Document format, where Discover Structure never enabled Select for the PDF model (2026-10-26)[^evidence]

[^evidence]: Field evidence
