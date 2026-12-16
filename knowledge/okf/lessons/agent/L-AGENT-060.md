---
type: "IDMC Lesson"
title: "EL8/EL9: install libxcrypt-compat and the EL7 libidn for pmdtm"
description: "On Rocky/RHEL 8-9 hosts or containers, CDI jobs can die before reading a row because `pmdtm` cannot load `libcrypt.so.1` (fix: `dnf install libxcrypt-compat`) and `libidn.so.11` (libidn v1 is in no EL8/EL9 repo: install…"
tags: ["agent", "recipe"]
x-idmc-id: "L-AGENT-060"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-08-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-08-19"}]
stale_after: "2026-12-17"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# EL8/EL9: install libxcrypt-compat and the EL7 libidn for pmdtm

On Rocky/RHEL 8-9 hosts or containers, CDI jobs can die before reading a row because `pmdtm` cannot load `libcrypt.so.1` (fix: `dnf install libxcrypt-compat`) and `libidn.so.11` (libidn v1 is in no EL8/EL9 repo: install `libidn-1.28-4.el7.x86_64.rpm` from vault.centos.org 7.9.2009 with `rpm -i --nodeps`). Verify with `ldd <agent_home>/apps/Data_Integration_Server/<ver>/ICS/main/bin/rdtm/pmdtm` showing no 'not found'. `pmdtm` is spawned per job, so no restart is needed. The load failure shows in `<agent_home>/apps/Data_Integration_Server/logs/tomcat/tomcat_<ver>.log`.

# Evidence

ldd clean; the next run succeeded 52/52 rows (2026-08-19)[^evidence]

[^evidence]: Field evidence
