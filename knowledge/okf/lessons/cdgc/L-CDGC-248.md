---
type: "IDMC Lesson"
title: "Metric 'business logic' holds the formula, BusinessTerm 'alias names' the synonyms; glossary parents can be any class"
description: "A Metric's business logic field carries the tenant's calculation (status filters, currency conversion, window, join path), the business-side analogue of a view's sourceStatementText; quote it, not just the description."
tags: ["cdgc", "fact"]
x-idmc-id: "L-CDGC-248"
x-idmc-kind: "FACT"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Metric 'business logic' holds the formula, BusinessTerm 'alias names' the synonyms; glossary parents can be any class

A Metric's business logic field carries the tenant's calculation (status filters, currency conversion, window, join path), the business-side analogue of a view's sourceStatementText; quote it, not just the description. A BusinessTerm's alias names (AliasNames) list the names the concept takes in tables (e.g. a term 'Net Revenue' surfacing as NET_SALES_AMT); use them as extra search probes. Domain, SubDomain, BusinessTerm and Metric can each be parented under any of the others, so read the parent's classType rather than assuming a Domain > SubDomain > Term chain.

# Evidence

The vendor's own Claude plugin skill, read 2026-11-19; not probed here[^evidence]

[^evidence]: Field evidence
