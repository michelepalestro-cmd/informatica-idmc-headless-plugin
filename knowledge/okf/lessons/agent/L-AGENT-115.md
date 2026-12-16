---
type: "IDMC Lesson"
title: "SESSSTARTTIME follows the runtime's local clock: US Eastern time on the Hosted Agent, the host zone (here UTC) on a Secure Agent"
description: "A load timestamp written from SESSSTARTTIME came out in New York local time from a task on the Informatica Cloud Hosted Agent."
tags: ["agent", "fact"]
x-idmc-id: "L-AGENT-115"
x-idmc-kind: "FACT"
generated: {"by": "idmc-mp/kb", "at": "2026-10-26"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-26"}]
stale_after: "2027-02-23"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# SESSSTARTTIME follows the runtime's local clock: US Eastern time on the Hosted Agent, the host zone (here UTC) on a Secure Agent

A load timestamp written from SESSSTARTTIME came out in New York local time from a task on the Informatica Cloud Hosted Agent. From a task on a Linux Secure Agent whose host runs in UTC it came out in UTC. Both tasks were in one taskflow. A stamp built this way therefore shifts by several hours when a task moves between runtimes, for example in a failover off the Hosted Agent. Write UTC explicitly (convert in the mapping, or let the target column default to the database's UTC clock), and record in the column description which clock it holds. The Hosted Agent value matches the UTC-4 'local' times of the v2 and activity-log fields ([L-AUTH-014](../auth/L-AUTH-014.md), [L-AUTH-094](../auth/L-AUTH-094.md)), so do not mix either with UTC stamps from a Secure Agent.

# Evidence

Rows from one taskflow: the Hosted Agent step stamped New York local time, the Secure Agent step UTC (2026-10-26)[^evidence]

[^evidence]: Field evidence
