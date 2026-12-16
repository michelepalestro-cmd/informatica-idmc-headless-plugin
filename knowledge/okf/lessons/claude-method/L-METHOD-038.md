---
type: "IDMC Lesson"
title: "Suspect your own input first: walls that were operator errors"
description: "Several written \"walls\" were inputs."
tags: ["claude-method", "gotcha", "404", "IDS_085"]
x-idmc-id: "L-METHOD-038"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-24"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Suspect your own input first: walls that were operator errors

Several written "walls" were inputs. `IDS_085` came from a truncated username or the wrong login domain, not a lockout. A v3 scan found "0 objects" because the type filter was wrong (`type=='DBMI'` returns 0 while the type is `DBMI_TASK`) and the objects sat in another user's project. A CAI publish `BAD_REQUEST "Invalid asset path"` came from the path format (`Explore/<project>/<folder>/<name>.PROCESS.xml` works). A 404 came from the wrong Content-Type. Before escalating, re-check host, full username, exact type names, path format and encoding, and remember that the v3 `q` type filter is not validated.

# Evidence

Each reached a written verdict before being walked back[^evidence]

[^evidence]: Field evidence

# Replaces

* [L-METHOD-101](../claude-method/L-METHOD-101.md)
