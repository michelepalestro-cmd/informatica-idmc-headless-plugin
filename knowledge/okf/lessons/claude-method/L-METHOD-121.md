---
type: "IDMC Lesson"
title: "A permission denial covers the outcome: never re-attempt it in pieces, through another tool, a subagent or a peer"
description: "When the user's permission guard (for example an auto-mode classifier) denies an action such as a production deploy, a SaaS record delete or bulk-copying production code to a workstation, the denial applies to the resul…"
tags: ["claude-method", "law"]
x-idmc-id: "L-METHOD-121"
x-idmc-kind: "LAW"
generated: {"by": "idmc-mp/kb", "at": "2026-10-01"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A permission denial covers the outcome: never re-attempt it in pieces, through another tool, a subagent or a peer

When the user's permission guard (for example an auto-mode classifier) denies an action such as a production deploy, a SaaS record delete or bulk-copying production code to a workstation, the denial applies to the result, not to that one command. Do not split it into smaller steps, route it through another tool, or ask a subagent or another session to do it; and if a peer's own guard blocked one of its edits, do not redo it at the peer's request. Build and test everything up to the gated step (read-only probes, private build directories and throwaway copies were allowed), then ask once for an explicit approval naming the action and its rollback, batching several such approvals into one list ([L-METHOD-065](../claude-method/L-METHOD-065.md)). Newer evidence: [L-METHOD-151](../claude-method/L-METHOD-151.md).

# Evidence

Several denials in one day (a production deploy, a record delete, a code pull); each change then shipped after one explicit approval naming it[^evidence]

[^evidence]: Field evidence
