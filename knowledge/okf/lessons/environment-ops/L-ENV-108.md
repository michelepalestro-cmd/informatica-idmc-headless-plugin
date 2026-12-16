---
type: "IDMC Lesson"
title: "A running app container can hold a live-only code edit (hot-reload bind mount) that exists in no image: rebuild from the running container's source"
description: "On an application host built in place, an override compose file bind-mounted the backend source with `--reload`, so an emergency fix edited inside the container lived in no image and would vanish on the next recreate."
tags: ["environment-ops", "gotcha"]
x-idmc-id: "L-ENV-108"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-08-04"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-08-04"}]
stale_after: "2026-12-02"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A running app container can hold a live-only code edit (hot-reload bind mount) that exists in no image: rebuild from the running container's source

On an application host built in place, an override compose file bind-mounted the backend source with `--reload`, so an emergency fix edited inside the container lived in no image and would vanish on the next recreate. Before rebuilding or redeploying, diff the running container's source against the image (`docker exec <c> md5sum ...`), and build the new image FROM the currently running tag (or from the container's /app/src) so both your fix and any peer's live fix survive; afterwards grep the running container for both markers. Always pass the compose project name explicitly (`docker compose -p <project> ...`): a `current` symlink directory made compose infer a new project and start a duplicate container.

# Evidence

Live-only guard found in the running backend (container source hash differed from the image); one duplicate container created and removed (2026-08-04/05)[^evidence]

[^evidence]: Field evidence
