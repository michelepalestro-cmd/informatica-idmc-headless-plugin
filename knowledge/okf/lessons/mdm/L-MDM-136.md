---
type: "IDMC Lesson"
title: "An ingress job loads nothing unless the taskflow accepts jobInstanceId and hands it to the mapping"
description: "The ingress job passes `jobInstanceId` to the taskflow."
tags: ["mdm", "gotcha"]
x-idmc-id: "L-MDM-136"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-12-24"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-12-24"}]
stale_after: "2027-04-23"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# An ingress job loads nothing unless the taskflow accepts jobInstanceId and hands it to the mapping

The ingress job passes `jobInstanceId` to the taskflow. Give the taskflow an input of that name, give the mapping an in-out parameter `jobInstanceId`, and assign one to the other in the data task step; then publish the taskflow. Run the taskflow only through the MDM job, never by itself.

# Evidence

Ingress failed without the hand-over and loaded with it (2026-12-23)[^evidence]

[^evidence]: Field evidence
