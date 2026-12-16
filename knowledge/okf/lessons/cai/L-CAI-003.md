---
type: "IDMC Lesson"
title: "The asset path must be Explore/<project>/<folder>/<name>.<TYPE>.xml; resolve it from the v3 catalog"
description: "An asset path such as `<project>/<folder>/<name>` ends the job ERROR with item BAD_REQUEST \"Invalid asset path.\" although the asset exists."
tags: ["cai", "overturned"]
x-idmc-id: "L-CAI-003"
x-idmc-kind: "OVERTURNED"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-28"}]
stale_after: "2027-01-26"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# The asset path must be Explore/<project>/<folder>/<name>.<TYPE>.xml; resolve it from the v3 catalog

An asset path such as `<project>/<folder>/<name>` ends the job ERROR with item BAD_REQUEST "Invalid asset path." although the asset exists. Send `Explore/` + the v3 object `path` + `.<TYPE>.xml`, where TYPE is PROCESS, GUIDE, AI_CONNECTION or AI_SERVICE_CONNECTOR. Resolve it with `GET /public/core/v3/objects?q=type=='<TYPE>'&limit=200`, match the last `path` segment to the asset name, and refuse to publish when zero or several objects match. A project name containing a space published fine. This, not a missing designer registration, was the cause of the September "Invalid asset path" wall. Supersedes [L-CAI-100](../cai/L-CAI-100.md).

# Evidence

BAD_REQUEST before and SUCCESS after the path fix (2026-09-24); 9/9 assets resolved by name and type and published (2026-09-28)[^evidence]

[^evidence]: Field evidence

# Replaces

* [L-CAI-100](../cai/L-CAI-100.md)
