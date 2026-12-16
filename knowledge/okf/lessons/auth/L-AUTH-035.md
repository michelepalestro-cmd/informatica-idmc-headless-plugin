---
type: "IDMC Lesson"
title: "IDS_085 at the wrong login domain is not a lockout; check the host before the password"
description: "Before concluding that an account is locked or its password changed, check that the login host matches the org's domain: an org provisioned on `dmp-us` returned `400 IDS_085` when its valid credentials were posted to `d…"
tags: ["auth", "overturned", "400", "404", "IDS_085", "IDS_086"]
x-idmc-id: "L-AUTH-035"
x-idmc-kind: "OVERTURNED"
generated: {"by": "idmc-mp/kb", "at": "2026-09-22"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-22"}]
stale_after: "2027-01-20"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# IDS_085 at the wrong login domain is not a lockout; check the host before the password

Before concluding that an account is locked or its password changed, check that the login host matches the org's domain: an org provisioned on `dmp-us` returned `400 IDS_085` when its valid credentials were posted to `dm-us` and 200 at its own domain, while its pod host returned 404 for the login path. Only `IDS_086` means locked, and retries against the wrong host still count toward a lockout.

# Evidence

Own domain 200, other domain 400 IDS_085, pod host 404 (2026-09-22)[^evidence]

[^evidence]: Field evidence

# Replaces

* [L-AUTH-082](../auth/L-AUTH-082.md)
