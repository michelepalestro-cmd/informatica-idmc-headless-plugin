---
type: "IDMC Lesson"
title: "Parse every document of a folder with a Structure Parser and keep the source file on each parsed row"
description: "Source = a warehouse view that lists the documents (one row per file with its path), filtered per flow on folder and extension in the source's Advanced filter; an Expression turns the server path into the local path of…"
tags: ["cdi", "recipe"]
x-idmc-id: "L-CDI-231"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-10-07"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Parse every document of a folder with a Structure Parser and keep the source file on each parsed row

Source = a warehouse view that lists the documents (one row per file with its path), filtered per flow on folder and extension in the source's Advanced filter; an Expression turns the server path into the local path of the connector's download folder (`REPLACESTR(1, PATH, '<server prefix>', '<local folder>')`) and feeds the parser's `FilePath`. In the parser's Output Fields tab, tick Passthrough on each output group: every incoming field except the one mapped to FilePath/Data then comes out on that group, so file name and path land on every parsed row. Land the `Unidentified` group too, so content no model can place never drops out silently. Give each document type its own flow and use Flow Run Order.

# Evidence

one run parsed 8 documents of 3 types into 32 rows, each with its file name and path; 0 rows unidentified[^evidence]

[^evidence]: Field evidence
