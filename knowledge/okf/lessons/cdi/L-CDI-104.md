---
type: "IDMC Lesson"
title: "Proven Expression cleanse formulas for name, email, phone, codes and a validity flag"
description: "- Name: plain `INITCAP(LTRIM(RTRIM(REG_REPLACE(full_name,' +',' '))))` lower-cases deliberate internal capitals (McDonald -> Mcdonald, MacArthur -> Macarthur) and capitalises lower-case particles (de la Cruz -> De La Cr…"
tags: ["cdi", "recipe"]
x-idmc-id: "L-CDI-104"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-10-03"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-03"}]
stale_after: "2027-01-31"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Proven Expression cleanse formulas for name, email, phone, codes and a validity flag

- Name: plain `INITCAP(LTRIM(RTRIM(REG_REPLACE(full_name,' +',' '))))` lower-cases deliberate internal capitals (McDonald -> Mcdonald, MacArthur -> Macarthur) and capitalises lower-case particles (de la Cruz -> De La Cruz), so it fights any other writer that keeps them. A per-word rule works with VARIABLE ports evaluated in order before the output port: collapse whitespace with `REG_REPLACE`, count words, extract word i with `REG_EXTRACT(v_nm, '^(\S+ ){i-1}(\S+).*$', 2)`, keep the typed word when it matches `^\p{Lu}\p{Ll}+(\p{Lu}\p{Ll}{2,}){1,2}$` (Unicode classes are accepted), keep a typed lower-case particle when it is neither the first nor the last word, otherwise `INITCAP` the word; join with `||` and fall back to `INITCAP` for names longer than the number of word ports (8). Anchor `REG_MATCH` alternations and put the longest alternatives first: an unanchored `(de|der|...)` took the first branch for 'der' and failed the whole-string match, so 'van der' came out 'van Der'; write `^(della|del|der|das|dos|den|da|de|di|do|du|la|le|van|von|ter|ten|bin|ibn|al|el)$`. Use the same rule in every writer of the name ([L-CAI-086](../cai/L-CAI-086.md)), and prove it with a scratch probe mapping that writes only a parity table, fed by a SQL source that UNIONs fixed test names with every live value, before swapping the live mapping (same GUID, OVERWRITE import). - Email: `LOWER(LTRIM(RTRIM(email)))`. - Phone to E.164: nested `IIF` over `REG_REPLACE(phone,'[^0-9]','')`. 10 digits → `'+1'||d`; 11 digits starting with 1 → `'+'||d`; else `''`. Emit this canonical form on the first run: a format dimension can read green over non-canonical stored values ([L-DQ-105](../dq-profiling/L-DQ-105.md)). - Canonical code: `DECODE(LOWER(LTRIM(RTRIM(tier))),'gold','Gold','silver','Silver','bronze','Bronze','Unknown')`. - Flag: `IIF(REG_MATCH(email_clean,'^[a-z0-9._%+-]+@[a-z0-9.-]+[.][a-z][a-z]+$'),'1','0')`. Newer evidence: [L-DQ-161](../dq-profiling/L-DQ-161.md).

# Evidence

52 rows transformed; changed-value counts per column verified; the validity flag exactly on the 4 malformed emails; the particle defect reproduced on a first probe run and disappeared with anchored, longest-first alternatives (2026-10-03)[^evidence]

[^evidence]: Field evidence
