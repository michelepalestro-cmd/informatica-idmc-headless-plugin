---
type: "IDMC Lesson"
title: "Re-point an exported package to another org: connections, runtime environments (AgentGroup objects), org ids, pre-commands, checksums"
description: "Edit every file of the v3 export, nested DTEMPLATE zips included: replace each old connection's federatedId and v2 id with the target org's tested connection (and its name in SYS entries); map each old runtime's federat…"
tags: ["migration", "recipe"]
x-idmc-id: "L-MIG-082"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-10-16"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-16"}]
stale_after: "2027-02-13"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Re-point an exported package to another org: connections, runtime environments (AgentGroup objects), org ids, pre-commands, checksums

Edit every file of the v3 export, nested DTEMPLATE zips included: replace each old connection's federatedId and v2 id with the target org's tested connection (and its name in SYS entries); map each old runtime's federatedId and v2 id to a target runtime per object (hosted or Secure Agent); replace the old org's v2 and v3 ids (profiles and CAI assets carry them); blank preProcessingCmd/postProcessingCmd values that call hosts the target cannot reach. Drop the old `SYS/<re>.AgentGroup.zip` and its exportedObjects entry and add, for EVERY target runtime that objects now reference, a `SYS/<re name>.AgentGroup.zip` (`runtimeEnvironment.json` = [{name, federatedId}] plus the original `metadata.meta`) and an exportedObjects entry (objectType AgentGroup, path /SYS, repoInfo.repoHandle = the runtime's v2 id). De-duplicate objectRefs (two old runtimes mapped onto one produce duplicates), rewrite `exportPackage.chksum` (spaces in paths escaped as '\ ', uppercase SHA-256) and string-scan the result for any old id. Import with REUSE. Refines [L-CONN-024](../connections/L-CONN-024.md).

# Evidence

One project imported on the first attempt (36 created, 4 reused); a second (28 tasks, 2 CDC tasks, CAI assets) imported after the bundle-template fix; every task then ran in the target org (2026-10-16)[^evidence]

[^evidence]: Field evidence
