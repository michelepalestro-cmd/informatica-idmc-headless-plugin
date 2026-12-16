---
type: "IDMC Lesson"
title: "Golden-record write-back must reach every copy the screens read, including the identity provider's login name, under strict invariants"
description: "A governed write-back of golden-record fields onto the system of origin should accept only a whitelist of identity, contact and address columns (never status, financial, lifecycle, keys or derived values), normalise eac…"
tags: ["mdm", "pattern"]
x-idmc-id: "L-MDM-074"
x-idmc-kind: "PATTERN"
generated: {"by": "idmc-mp/kb", "at": "2026-10-03"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-03"}]
stale_after: "2027-01-31"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Golden-record write-back must reach every copy the screens read, including the identity provider's login name, under strict invariants

A governed write-back of golden-record fields onto the system of origin should accept only a whitelist of identity, contact and address columns (never status, financial, lifecycle, keys or derived values), normalise each golden value to the source's own convention before comparing (for example phone to +E.164) so an unchanged record writes nothing, push only records the DQ rules mark valid, audit every change by record id with before and after values and no raw PII in the audit key, and arrive through the application's own API with service credentials (one writer of golden data into the app, [L-CAI-088](../cai/L-CAI-088.md)). Before calling a write-back done, list every copy the screens actually read (database rows, the identity provider's profile and token claims, the CRM, caches): web and mobile apps usually render the person's name from the login token (a name claim taken at sign-in), so a DQ-corrected name (for example an ALL CAPS sign-up) reached the database but stayed wrong in every app. Update the identity-provider user too, only when the words are equal ignoring case (a re-casing, never another person's name), keeping its own first/last split, never failing the write-back on an identity-provider error, and audited; make the web session re-read userinfo about once a minute, let mobile prefer the API profile value when the email matches, and back-fill logins that already differ. Measured: source insert to database and identity provider corrected in 1.5-2.7 min (the golden mapping plus a 120 s activation loop), and an open web session followed about 20 s later. During that gap the golden record is clean while the write-back has not landed, so a page that shows both disagrees: poll until they match (every 5-10 s, up to 3 min). For erasure, the opposite direction, see [L-DBMI-051](../dbmi-cdc/L-DBMI-051.md).

# Evidence

End-to-end browser tests on web and mobile for ALL CAPS sign-ups, 5 of 5: the name corrected in the database, the identity provider and an open session; both page cards agreed about 85 s after sign-up without a reload; 18 of 31 drifted logins back-filled, drift 0 of 30 afterwards (2026-10-02/03)[^evidence]

[^evidence]: Field evidence
