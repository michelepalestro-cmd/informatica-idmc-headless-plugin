---
type: "IDMC Lesson"
title: "Azure Native IDMC org create from the CLI: the informatica extension, the free plan's own term id, a managed identity and an Informatica Region"
description: "Use `python -m azure.cli informatica data-management organization create -g <rg> -n <name> -l <region> --company-details @company.json --user-details @user.json --marketplace-details @mkt.json` (in git-bash call azure.c…"
tags: ["auth", "recipe"]
x-idmc-id: "L-AUTH-097"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-11-10"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-10"}]
stale_after: "2027-03-10"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Azure Native IDMC org create from the CLI: the informatica extension, the free plan's own term id, a managed identity and an Informatica Region

Use `python -m azure.cli informatica data-management organization create -g <rg> -n <name> -l <region> --company-details @company.json --user-details @user.json --marketplace-details @mkt.json` (in git-bash call azure.cli through python, [L-ENV-016](../environment-ops/L-ENV-016.md)). The marketplace offer is publisher informatica, offer prod-idmc_as_azure_native_isv_service, plan idmc_ans_public ('Informatica CDI'); the term id must be the plan's own (read it from the offer's plan availabilities), a guessed term fails validation. The newer API version also needs a managed identity and an Informatica Region, which no Azure API lists (the portal shows a dropdown); the company 'business' field is the business type, and country takes 'USA'. Register the Microsoft.SaaS and Microsoft.Marketplace resource providers first (free; a documented cause of ISV signup failures).

# Evidence

Request passed Azure validation and reached provisioning once the term id, identity and region were set (2026-11-10)[^evidence]

[^evidence]: Field evidence
