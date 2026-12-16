---
type: "IDMC Lesson"
title: "An org that looked walled had full access; the real blocker was the missing Secure Agent"
description: "A login landed directly in the org with its full privilege set (876 privileges, 38 roles), and connection create and delete both succeeded; the only blocker was that the org had no Secure Agent."
tags: ["auth", "overturned"]
x-idmc-id: "L-AUTH-056"
x-idmc-kind: "OVERTURNED"
generated: {"by": "idmc-mp/kb", "at": "2026-07-25"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-07-25"}]
stale_after: "2026-11-22"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# An org that looked walled had full access; the real blocker was the missing Secure Agent

A login landed directly in the org with its full privilege set (876 privileges, 38 roles), and connection create and delete both succeeded; the only blocker was that the org had no Secure Agent. Before calling an org inaccessible, log in, read the privileges and try a free create and delete.

# Evidence

Login plus connection create/delete (2026-07-25)[^evidence]

[^evidence]: Field evidence

# Replaces

* [L-AUTH-083](../auth/L-AUTH-083.md)
