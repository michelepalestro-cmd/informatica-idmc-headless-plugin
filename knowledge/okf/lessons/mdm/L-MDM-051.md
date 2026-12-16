---
type: "IDMC Lesson"
title: "Cut over to native MDM only after a zero-drift reconcile, gated behind the runtime probe"
description: "Order: the one Modeler step, ingest, first match/merge, then a native-versus-stand-in reconcile (party count, cross-references, survivorship winners) that must show zero drift, then QA sign-off and approval, and only th…"
tags: ["mdm", "process"]
x-idmc-id: "L-MDM-051"
x-idmc-kind: "PROCESS"
generated: {"by": "idmc-mp/kb", "at": "2026-07-08"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-07-08"}]
stale_after: "2026-11-05"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Cut over to native MDM only after a zero-drift reconcile, gated behind the runtime probe

Order: the one Modeler step, ingest, first match/merge, then a native-versus-stand-in reconcile (party count, cross-references, survivorship winners) that must show zero drift, then QA sign-off and approval, and only then re-point consumers (a configuration flip). Gate the reconcile harness behind the ingest-POST probe ([L-MDM-008](../mdm/L-MDM-008.md)) so it reports DEFERRED and exits 0 until the entity is live.

# Evidence

harness gated and exiting cleanly before deploy (2026-07-05); cutover plan (2026-07-07/08)[^evidence]

[^evidence]: Field evidence
