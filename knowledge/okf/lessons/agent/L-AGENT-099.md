---
type: "IDMC Lesson"
title: "The Data Integration Server runs only 2 DTMs at once by default: measure the queue, then raise maxDTMProcesses cloud-side"
description: "Every mapping-task session waits for a slot in the Data Integration Server (DIS) DTM pool."
tags: ["agent", "perf"]
x-idmc-id: "L-AGENT-099"
x-idmc-kind: "PERF"
generated: {"by": "idmc-mp/kb", "at": "2026-09-29"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# The Data Integration Server runs only 2 DTMs at once by default: measure the queue, then raise maxDTMProcesses cloud-side

Every mapping-task session waits for a slot in the Data Integration Server (DIS) DTM pool. Its size is the Tomcat property `maxDTMProcesses`; with no such line in `tomcat.cfg` the documented default 2 applies, and DIS logs it at startup in `<agent_home>/apps/Data_Integration_Server/logs/tomcat/tomcat_<disVersion>.log` as `maxDTMProcesses(poolSize)=2`. Each session logs 'Submit job to thread pool queue', 'Creating DTM process' and 'DTM process started'; the gap between the first and the last is its queue wait. With the default pool an orchestrator that starts 4 tasks at once never gets more than 2 concurrent DTMs, so its speed-up is capped however many tasks it submits. CPU was not the limit: a warehouse-bound DTM spends most of its 14-20 s waiting on the warehouse load or query job and only about 2 s on JVM start. Fix: add the Custom Configuration row Data Integration Server / TOMCAT_CFG / `maxDTMProcesses` = N (the Tomcat type does not list this property, so it must be a custom row; headless through the agent.do form, [L-AGENT-088](../agent/L-AGENT-088.md)), together with the DTM heap (`JVMOption1=-Xmx2048m`, type DTM, [L-AGENT-056](../agent/L-AGENT-056.md)), so both survive version rolls. Size N to memory (about 0.5-1 GB per DTM plus heap headroom inside the agent's memory limit) and to the vCPUs (4 on a 4-vCPU host shared with a second agent); on hosts too small for 2 DTMs go the other way (`maxDTMProcesses=1`, [L-DQ-098](../dq-profiling/L-DQ-098.md)). Apply it in a drained window: the save restarts DIS by itself about 1.5-2 min later and may roll it to a pending build; the old JVM kept dispatching until the new one's tunnel opened (no dispatch gap was seen) and lingered 5-8 min, so verify on the running DIS and DTM command lines (`ps -o args`) and the new startup log line, not on the newest version directory. Re-measure the queue-wait histogram (aim for p90 under 10 s), sample concurrent DTM child processes, and add a soak check that alerts when the pool size or the heap drifts from the intended values.

# Evidence

Default pool, 472 sessions: queue wait p50 13.9 s, p90 39.7 s, p99 70.1 s, max 76.3 s; 61% waited over 10 s; at most 2 concurrent DTMs. After the cloud-side row (N=4) plus a 2 GB DTM heap: the startup log showed poolSize=4; a 15-minute burst sampled every 5 s reached 4 concurrent DTMs, minimum MemAvailable 10.1 GB, agent unit peak 7.55 GB under a 12 GB MemoryHigh; a 40-task full refresh ran 40/40 in 321 s and an event lane's record-to-golden time fell from 62-85 s to 47 s[^evidence]

[^evidence]: Field evidence
