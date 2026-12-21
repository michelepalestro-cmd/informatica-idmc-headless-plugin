---
type: "IDMC Lesson"
title: "Azure resources: label them, don't rename them; tag writes replace the whole tag set"
description: "Azure VM resource names cannot be changed (a rename is a delete and recreate): label hosts with tags instead (`alias=`, `role=`, `keep=true`, `status=`), for example to mark a sample or abandoned resource group so nobod…"
tags: ["environment-ops", "gotcha"]
x-idmc-id: "L-ENV-076"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-20"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Azure resources: label them, don't rename them; tag writes replace the whole tag set

Azure VM resource names cannot be changed (a rename is a delete and recreate): label hosts with tags instead (`alias=`, `role=`, `keep=true`, `status=`), for example to mark a sample or abandoned resource group so nobody points IDMC connections at it. With `python -m azure.cli` ([L-ENV-016](../environment-ops/L-ENV-016.md)), `resource tag -g <resource-group> -n <name> --resource-type <type> --tags k=v ...` replaces the entire tag set, and older CLI builds have no `--operation merge`, so read the existing tags first and send them back with the new ones. `vm update --set tags.keep=true` was rejected for a boolean-looking value while `resource tag` accepted it. Tag one resource per call, spaced out and retried, because bursts from behind a proxy get reset ([L-ENV-015](../environment-ops/L-ENV-015.md)); read the tags back with `-o tsv` and include a positive control. Change the OS hostname only after checking what has it built in, such as external URLs in services on the box.

# Evidence

A VM labelled with three tags, then 14 resources and a resource group tagged, all read back and verified; `--set` rejected and `resource tag` accepted[^evidence]

[^evidence]: Field evidence
