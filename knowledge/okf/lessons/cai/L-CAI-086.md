---
type: "IDMC Lesson"
title: "Naive title-casing in CAI logic breaks real names"
description: "Word-by-word title-casing lower-cases deliberate internal capitals (McDonald-style names) and a naive first/last split puts only the first word of a compound given name into FirstName."
tags: ["cai", "gotcha"]
x-idmc-id: "L-CAI-086"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-03"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-03"}]
stale_after: "2027-01-31"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Naive title-casing in CAI logic breaks real names

Word-by-word title-casing lower-cases deliberate internal capitals (McDonald-style names) and a naive first/last split puts only the first word of a compound given name into FirstName. Keep deliberate internal capitals, capitalise after apostrophes (straight and curly) and hyphens, keep lower-case particles (de, la, van) in mid-name, take the last name as the last word plus a suffix (Jr., III) plus the particles just before it, and accept optional typed first and last name inputs. A rule that held without damaging correctly typed values: INITCAP each word with space, hyphen, straight and curly apostrophe as delimiters; keep the typed word when it matches `^\p{Lu}\p{Ll}+(\p{Lu}\p{Ll}{2,}){1,2}$` (deliberate inner capitals); keep a typed lower-case particle in mid-name when the name has more than two words (da das de del della der di do dos du la le van von den ter ten bin ibn al el); otherwise INITCAP, so ALL CAPS and random case are still fixed. For addresses: collapse runs of spaces, title-case street and city only when the value was typed all lower-case (keeps 'NE', 'McKinney'), and upper(trim()) the state. Put the same rule in every writer of the name (every target of the golden mapping, [L-CDI-104](../cdi/L-CDI-104.md), the real-time CAI path and the CRM sync): with two different rules the passes flip names back and forth. Bracketed tombstones such as '[erased]' get re-cased by the cleanse, so match tombstones case-insensitively downstream.

# Evidence

defect list from a scripted story run and a 10-case verification set (2026-09-28); re-import plus a time-travel diff around the first run: 830/830 and 875/875 rows with 0 unintended changes, and typed names held in the database, the login, the CRM and the warehouse for 23 h of lanes (2026-10-03)[^evidence]

[^evidence]: Field evidence
