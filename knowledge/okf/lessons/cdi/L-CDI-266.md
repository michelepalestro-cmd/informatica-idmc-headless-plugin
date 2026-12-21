---
type: "IDMC Lesson"
title: "Generate a Verifier (address verification) transformation headless"
description: "TmplVerifier (advanced `version`=R37) with groups `Input group:` (input, all-fields rule) and `MappletOutputTx_Output` (output); `verifierAssetId` = '@<asset frs id>'; `inputFields` and `outputFields` are VerifierFields…"
tags: ["cdi", "route"]
x-idmc-id: "L-CDI-266"
x-idmc-kind: "ROUTE"
generated: {"by": "idmc-mp/kb", "at": "2026-11-01"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-01"}]
stale_after: "2027-03-01"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Generate a Verifier (address verification) transformation headless

TmplVerifier (advanced `version`=R37) with groups `Input group:` (input, all-fields rule) and `MappletOutputTx_Output` (output); `verifierAssetId` = '@<asset frs id>'; `inputFields` and `outputFields` are VerifierFields lists of TxField named after the asset's ports (Address_Lines_1 128, Postal_Code_1 15, ...); `inputGroups` = one TmplVerifierGroup `Input group:` with fieldMappingMode MANUAL and a FieldMapping of TxFieldMapping {name = incoming field, txField = reference to the input TxField}. Incoming fields pass through to the output group. List the asset in the package as type VERIFIER. Shape harvested from a designer-built mapping; imported valid and ran.

# Evidence

Generated mapping imported valid=true and ran to completion (2026-11-01)[^evidence]

[^evidence]: Field evidence
