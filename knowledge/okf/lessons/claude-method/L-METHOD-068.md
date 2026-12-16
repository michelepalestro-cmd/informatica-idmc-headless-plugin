---
type: "IDMC Lesson"
title: "Guard run harnesses with explicit approval flags"
description: "A harness that can trigger IPU-consuming or deploy-dependent runs refuses to run unless explicit approval flags are present (for example `RUN_APPROVED=1` plus a flag asserting that the prerequisite UI step was done)."
tags: ["claude-method", "law"]
x-idmc-id: "L-METHOD-068"
x-idmc-kind: "LAW"
generated: {"by": "idmc-mp/kb", "at": "2026-09-23"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Guard run harnesses with explicit approval flags

A harness that can trigger IPU-consuming or deploy-dependent runs refuses to run unless explicit approval flags are present (for example `RUN_APPROVED=1` plus a flag asserting that the prerequisite UI step was done). Build and commit the harness, but do not run it until the gate is satisfied.

# Evidence

A harness was built and committed, then held until the gate cleared[^evidence]

[^evidence]: Field evidence
