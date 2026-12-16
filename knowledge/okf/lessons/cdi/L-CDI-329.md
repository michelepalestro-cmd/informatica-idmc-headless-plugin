---
type: "IDMC Lesson"
title: "mttask lastRunTime is epoch milliseconds while createTime/updateTime are ISO strings"
description: "In `GET /api/v2/mttask/frs/<id>` the same response has createTime and updateTime as ISO-8601 UTC strings but lastRunTime as a JSON number of epoch milliseconds (e.g."
tags: ["cdi", "gotcha"]
x-idmc-id: "L-CDI-329"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# mttask lastRunTime is epoch milliseconds while createTime/updateTime are ISO strings

In `GET /api/v2/mttask/frs/<id>` the same response has createTime and updateTime as ISO-8601 UTC strings but lastRunTime as a JSON number of epoch milliseconds (e.g. 1794466734000 = 2026-11-12T06:58:54Z), contrary to the 'all dates are ISO' convention. Parse numbers as milliseconds; treat 0, null or missing as unknown rather than 'never ran'. Whether a run triggered only from a taskflow updates it is unverified, and it is not 'last successful run'.

# Evidence

Public third-party code read 2026-11-19 (confidence high: code plus its tests, change notes or live-check notes, or vendor documentation bundled in the repository); not probed here[^evidence]

[^evidence]: Field evidence
