---
type: "IDMC Lesson"
title: "A cloned file-pickup mapping keeps the clone source's pattern file: it lists the other project's folders and never its own"
description: "A SharePoint (or any file) pickup copied from another project keeps the source's runtime attribute 'Indirect File Path' (a pattern file on the agent) in both runtimeAttributes and oprRuntimeAttributes."
tags: ["cdi", "gotcha"]
x-idmc-id: "L-CDI-242"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-09"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A cloned file-pickup mapping keeps the clone source's pattern file: it lists the other project's folders and never its own

A SharePoint (or any file) pickup copied from another project keeps the source's runtime attribute 'Indirect File Path' (a pattern file on the agent) in both runtimeAttributes and oprRuntimeAttributes. It runs green but lists only the folders of the project it was cloned from. Give each pickup its own pattern file (one line per folder depth, URL-encoded) and patch both attributes in place (export -> edit the IMF -> import OVERWRITE; the task keeps the same mapping GUID). Never edit the shared file: the original project still reads it.

# Evidence

cloned pickup listed 6 files of the original project; patched to its own file (2 patterns)[^evidence]

[^evidence]: Field evidence
