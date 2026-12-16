---
type: "IDMC Lesson"
title: "A new org's catalog tenant is provisioned by the first interactive open of Data Governance and Catalog; until then cdgc-api answers 0-byte 200s"
description: "In a new org with CDGC licensed, `cdgc-api.<domain>` and `idmc-api.<domain>` answered 0-byte 200 for real and bogus paths alike (gateway prefix routing, L-AUTH-006), and a headless browser open of the catalog hung on 'L…"
tags: ["cdgc", "fact", "404"]
x-idmc-id: "L-CDGC-213"
x-idmc-kind: "FACT"
generated: {"by": "idmc-mp/kb", "at": "2026-10-16"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-16"}]
stale_after: "2027-02-13"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A new org's catalog tenant is provisioned by the first interactive open of Data Governance and Catalog; until then cdgc-api answers 0-byte 200s

In a new org with CDGC licensed, `cdgc-api.<domain>` and `idmc-api.<domain>` answered 0-byte 200 for real and bogus paths alike (gateway prefix routing, [L-AUTH-006](../auth/L-AUTH-006.md)), and a headless browser open of the catalog hung on 'Loading...'. Right after a user opened Data Governance and Catalog once in a normal browser, `GET ccgf-catalog-source-management/api/v1/datasources` returned real JSON (totalElements 0) and a bogus path a 404 problem+json. Make that one interactive open part of org setup before any catalog automation; a new tenant may also lack the built-in classifications ([L-CDGC-204](../cdgc/L-CDGC-204.md)). Refines [L-CDGC-204](../cdgc/L-CDGC-204.md).

# Evidence

0-byte 200s before, real JSON and 404s minutes after the first browser open (2026-10-16)[^evidence]

[^evidence]: Field evidence
