---
type: "IDMC Lesson"
title: "Start a new listener safely: publish its connection with the consumer enabled='false', publish the processes, then republish the connection with enabled='true'"
description: "Author the consumer with `enabled=\"false\"`: publishing the connection then starts only its producer routes, so no consumer runs before its process exists."
tags: ["cai", "recipe"]
x-idmc-id: "L-CAI-119"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-10-08"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-08"}]
stale_after: "2027-02-05"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Start a new listener safely: publish its connection with the consumer enabled='false', publish the processes, then republish the connection with enabled='true'

Author the consumer with `enabled="false"`: publishing the connection then starts only its producer routes, so no consumer runs before its process exists. Publish the listener processes, then re-import the connection with `enabled="true"` (OVERWRITE) and republish it: the agent's catalina log shows 'Starting route ... <conn>:<eventSource>' and 'Subscribed to topic(s)', and the consumer group turns STABLE with members. A new consumer group with `autoOffsetReset=earliest` then processes everything still retained in the topic, which is how a subscriber added later catches up on history. Republishing a connection restarts all of its event sources, so give a subscriber that you start and stop on its own a connection of its own.

# Evidence

consumers enabled='false' at the first publish (only producer routes started), processes published, connection republished enabled='true', consumer groups STABLE (2026-10-08); a subscriber added later on a new group replayed 31 retained records (2026-10-08)[^evidence]

[^evidence]: Field evidence
