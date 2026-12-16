---
type: "IDMC Lesson"
title: "False greens: never score from a status, a container state or an issue state"
description: "Each acceptance box needs a positive observation of correct behaviour: the right content (not just a 200), rows present in the target (not just a connection success), a completed authenticated journey (not just a login…"
tags: ["claude-method", "law", "404"]
x-idmc-id: "L-METHOD-041"
x-idmc-kind: "LAW"
generated: {"by": "idmc-mp/kb", "at": "2026-09-08"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# False greens: never score from a status, a container state or an issue state

Each acceptance box needs a positive observation of correct behaviour: the right content (not just a 200), rows present in the target (not just a connection success), a completed authenticated journey (not just a login page), data flowing end to end (not just containers Up). Recorded false greens: a hostname returning 200 while routed to the wrong application; containers Up (healthy) over a pipeline that had processed nothing for 38 hours; health checks green while every route returned 500; items marked Done whose code was not on disk; tests green while the app could not parse a request body; a swallowed 404 read as a count of 0. Quote the command and its output as evidence. Newer evidence: [L-METHOD-147](../claude-method/L-METHOD-147.md).

# Evidence

Seven false greens in one night, all of the same shape[^evidence]

[^evidence]: Field evidence
