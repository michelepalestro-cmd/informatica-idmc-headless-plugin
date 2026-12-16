---
type: "IDMC Lesson"
title: "Debian 12: symlink libidn.so.11 to libidn.so.12 for pmdtm"
description: "Profiling and some DTM work run the native `pmdtm` (`<DIS>/.../ICS/main/bin/rdtm/`), whose `libpmcurl.so` links `libidn.so.11`; Debian 12 ships only `libidn.so.12`, so every profile dies at launch with 'error while load…"
tags: ["agent", "recipe"]
x-idmc-id: "L-AGENT-059"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-07-06"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-07-06"}]
stale_after: "2026-11-03"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Debian 12: symlink libidn.so.11 to libidn.so.12 for pmdtm

Profiling and some DTM work run the native `pmdtm` (`<DIS>/.../ICS/main/bin/rdtm/`), whose `libpmcurl.so` links `libidn.so.11`; Debian 12 ships only `libidn.so.12`, so every profile dies at launch with 'error while loading shared libraries: libidn.so.11' and exit 127 (the same gap also showed as a DTM exit 134). Fix durably, three ways: a system symlink `/usr/lib/x86_64-linux-gnu/libidn.so.11 -> libidn.so.12` (survives reboots and agent re-syncs, which rewrite only the agent directory); a copy in a compat directory registered in `/etc/ld.so.conf.d/` plus `ldconfig`; and the compat directory on the agent's `LD_LIBRARY_PATH` in `agent_start.sh`. Verify with `env -u LD_LIBRARY_PATH ldd pmdtm`; `ldconfig -p` will not list the .11 name, which is fine. libidn 1.x is ABI-compatible across that SONAME bump.

# Evidence

1,965 exit-127 failures before, 0 after; profiled columns 0 -> 671 in an hour (2026-06-28); DTM exit 134 cleared (2026-07-06)[^evidence]

[^evidence]: Field evidence
