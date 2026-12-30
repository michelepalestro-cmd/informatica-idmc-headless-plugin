---
type: "IDMC Guide"
title: "Set up MDM SaaS Headless, End to End"
description: "How do I stand up Multidomain MDM for my own kind of record (a property, a machine, a part), from an empty org to millions of mastered records, without clicking through the Modeler? Which steps come first, which cannot be undone, and how is each one proven?"
tags: ["mdm", "guide"]
x-idmc-id: "G:10-mdm/06-set-up-mdm-headless-end-to-end"
x-idmc-source: "knowledge/10-mdm/06-set-up-mdm-headless-end-to-end.md"
generated: {"by": "idmc-mp/kb", "at": "2026-12-25"}
sources: [{"id": "source", "resource": "knowledge/10-mdm/06-set-up-mdm-headless-end-to-end.md", "title": "Source document (edit this, then rebuild)"}]
stale_after: "2027-04-24"
---

# Set up MDM SaaS Headless, End to End

**Answers:** How do I stand up Multidomain MDM for my own kind of record (a property, a machine, a part), from an empty
org to millions of mastered records, without clicking through the Modeler? Which steps come first, which cannot be
undone, and how is each one proven?

**Read when:** starting a new MDM domain; moving a warehouse's master records into MDM; an ingress job is slow, loads
nothing or loads damaged values.

**Key rules:**
- Prove the design on marked test copies first. No real load until the owner has accepted cleaning, winners and matching.
- The model, its cleaning and its job definitions can be saved over REST (L-MDM-132); jobs start over REST (L-MDM-133).
  These are console routes, not documented ones: export first, read back after.
- The entity id has no dot in it, or the fast connector will not see it (L-MDM-134).
- Order: ranking, quality rules, cleaning, match model, then the first record. Nothing is applied later to records that
  are already in (L-MDM-098, L-MDM-144). For a later ranking change, a Reprocess Master Data job is documented (L-MDM-167, *untested*).
- Test every rule in the engine that will run it, against the whole value (L-MDM-146, L-DQ-177).

**Related:** [Runtime vs design](../../../10-mdm/01-mdm-saas-runtime-vs-design.md) · [Records](../../../10-mdm/02-mdm-records-ingest-search-export-cleanup.md) ·
[Modeling and match-merge](../../../10-mdm/03-business-360-modeling-match-merge.md) · [Licensing](../../../10-mdm/04-p360-vs-mdm-saas-licensing-notes.md) ·
[Mastering a table](../../../10-mdm/05-mastering-a-table-repeatable-playbook.md) · [Lessons: MDM](../../../10-mdm/lessons.md)

**Last verified:** 2026-12-25, one trial org, one custom entity, 276,222 records in and out, plus a match test on invented and real records. Steps marked *untested* were not run.

> **Summary.** Know the data, fix the licence questions, build the model from an exported template, set winners and rules,
> prove cleaning and matching on invented records, then load through a Data Integration mapping started by an MDM ingress
> job. 200,000 records loaded in 743 seconds; the load step has a large fixed cost, so few large jobs beat many small ones.

---

## 0. Which tool does which step

Nothing in this guide needs a click, except what is marked *person*. Order of choice: a documented REST call, then the
console's own API (undocumented: export first, read back after), then the console itself. MCP plays a small part in MDM.

| Step | Tool | Where |
|---|---|---|
| Sign in, prove the org | REST, `toolkit/check_login.py`, `toolkit/lib/idmc_session.py`; the session lasts about 20 to 30 minutes, so long scripts sign in again | L-MDM-003 |
| Password, licence, access key | *person* | |
| Secure Agent and connections | agent on a VM (*person* gives the install token), connection over REST | [Secure Agent](../../../02-secure-agent/README.md) |
| Sources, entity, lists, ranking, checks, match model | console API, `toolkit/lib/idmc_mdm.py get / save` | L-MDM-132, L-MDM-148 |
| Cleaning rules | rule specifications as an import package over REST | section 4 |
| Publish Informatica's MDM processes | Application Integration REST | L-MDM-145 |
| Mappings for cleaning, loading, exporting | `toolkit/mapgen` (generator), deployed over REST | section 6 |
| Load, match, merge, index, export jobs | REST, `toolkit/lib/idmc_mdm.py run / status` | L-MDM-133, L-MDM-151 |
| One record: write, read, search | REST | [Records](../../../10-mdm/02-mdm-records-ingest-search-export-cleanup.md) |
| Join and split two records by hand | REST | L-MDM-155 |
| Try a match rule in seconds | REST, Search Match | L-MDM-156 |
| Look up a master from an assistant | MCP, Customer Identification server: `search_master_record`, `get_master_record_details` (documented, *untested* here). No MCP tool was found that models, loads or exports | L-MDM-027 |

---

## 1. Settle what cannot be changed later

| Question | Why now |
|---|---|
| Which records count for the licence (source records or masters), and how many does this org allow? | The Licenses page may show no number. Only Informatica can say; get it in writing before a national load |
| When does the licence end, and what replaces MDM then? | A master id that lives only in MDM ends with it. Keep your own key in `businessId` |
| Is address verification licensed for batch, and at what price? | The rule can be wired and still do nothing |
| Entity id: plain, without a namespace | L-MDM-134. Records do not move between entities |
| Which data must not enter (people, contracts, secrets)? | Deleting later is slower than leaving out |

## 2. Know the data before the model

Write three sheets and have the owner read them. MDM shows a field's name, not its meaning, so the sheets stay the reference.

1. **Fields:** every source column, its definition, whether it holds data, its MDM field, or the reason it stays out.
2. **Record types:** every type, what it is, and what is impossible for it (a house has no unit; a large building may well
   exceed a house's size limit).
3. **Existing rules:** each rule in today's SQL, Python and mappings: what it does, for which types and regions, and its place
   in MDM: cleaning, quality rule, ranking, match rule, reference data, or "stays upstream".

A rule that looks at one record fits in MDM. A rule that compares many records (a majority spelling, a regional median, a
source trusted only where it agrees with others) does not: compute it before the load and send the result in.

## 3. Build the model

1. Export an entity of the same kind of org as a template (L-MDM-013) and change it in code, so it can be made again.
2. Save sources, then the entity, then the match model. Try the package import; when it answers a bare `Internal error`, save
   the object with `toolkit/lib/idmc_mdm.py save <type> <file>`, which lists the faults field by field (L-MDM-135).
3. Text for anything with leading zeros (postal codes, region codes, parcel or part numbers).
4. One source ranking per field: MDM has no exception by type. Let a quality rule fail the impossible value, so the next
   source wins (L-MDM-143).
5. Read the model back and count fields, sections, rankings and rules.

Prove it with the ingest gate and a fake entity (L-MDM-008).

## 4. Cleaning, and where to run it

| Where | Good for | Watch |
|---|---|---|
| Inside MDM (enrichment with rule specifications) | every way in: file, API, screen; MDM shows the raw value and the rule | saved rules reach all servers after about a minute (L-MDM-144) |
| In the mapping before MDM | the same rule specifications on bulk data | another engine: `$1` is written as text (L-DQ-177) |

Test rules without MDM: a mapping from file to file that runs each rule over real records of every type and region, plus
copies with injected faults. Compare every row with separately written code, and compare the whole value. Then run the same
rules on a few records inside MDM. A rule with several inputs (value and type) is a normal rule specification.

## 5. Winners and matching

- **Winners:** invent one entity in every source with a different value per field, merge, and read which value won. Repeat
  with a bad value in the best source.
- **Matching:** test with groups of three to ten copies, not pairs (L-MDM-141). Leave missing keys empty (L-MDM-142). Score
  two numbers against a known answer: how many joined pairs are right, and how many true pairs were found.
- **First load with a key you trust:** map it to `businessId`; no match job is needed (L-MDM-140). Test the key first.
- The processes behind match, index, ingress and file import must be published in the org (L-MDM-145).

## 6. The bulk road in

```
source -> mapping (rules, businessId, source key) -> Business 360 FEP target
       -> taskflow (input jobInstanceId) -> MDM ingress job definition -> run
```

1. **Secure Agent** with Data Integration, Data Quality and the Business 360 FEP connector. Its size is not the limit: it read
   and cleaned 200,000 records while MDM's load step took most of the time.
2. **Mapping** with an in-out parameter `jobInstanceId`. Build it with `toolkit/mapgen`; rebuild before each deploy.
3. **Taskflow** that takes `jobInstanceId` and hands it on (L-MDM-136). Publish it. Read its new id back (L-MDM-138).
4. `python3 toolkit/lib/idmc_mdm.py targets <taskflowId>`: MDM must name your entity.
5. **Job definition** with field `TASKFLOWS` (L-MDM-137) and `continueOnError` as you decide.
6. `python3 toolkit/lib/idmc_mdm.py run Ingress <definition> --execute --expect-org <orgIdV3>`, once.
7. `python3 toolkit/lib/idmc_mdm.py status <jobId> --wait 1800`: read loaded, failed and merged counts per step.

| Load (17 columns, cleaned before MDM) | Whole job | Records a second | MDM load step |
|---|---|---|---|
| 20,000 | 592 s | 34 | 380 s |
| 4 x 20,000 at once | 622 s | 129 | 431 to 465 s |
| 200,000 | 743 s | 269 | 379 s |

Use few large jobs (L-MDM-139). Jobs of millions, several large jobs at once, and full-width records are *untested* here.
Other ways in: the File Import screen or API (27 records a second for 20,000, cleaning in MDM) and single-record ingest
(24 a second with 16 calls at once); fine for tests, not for millions.

## 7. Gates before the real load

1. Every source column has a place or a written reason.
2. Every rule is right in the engine that runs it, for every type and region.
3. Winners are right, also with bad values in the best source.
4. Matching passes both bars on groups of three and more.
5. A sample load is read back whole: count, master, every field.
6. The owner has looked at real examples and accepted them.
7. The record limit is confirmed in writing.
8. A stop rule and a way back exist: marked batches, a list of what was sent, no resend without a check.

Load the best-known record type first, one source at a time, and read back after every batch.

## 8. Lists under a record (sales, taxes, source ids)

1. Make a field group in the entity for each list. Facts with one value per record stay at the root, where each field has its
   own ranking (L-MDM-150).
2. Load a list as a second target of the same mapping: object `<entity>.<Group>`, with `<Group>_parentId` holding the parent's
   source key. Read the real field names first (L-MDM-154).
3. Give each entry a fixed key of your own, or every load adds it again (L-MDM-161). Build that key in the mapping: one event
   told by three sources is one entry.
4. Dates from text files need the session's format, or rows vanish with only a warning (L-CDI-339).
5. Links between records of one entity load at about 3 a second: keep the parent's id as a field as well (L-MDM-159).

## 9. Ranking and match rules that hold up

- One job per source, or ranking cannot work (L-MDM-162). Rank every field that differs from the entity's default (L-MDM-160).
- Give verified addresses their own source, ranked first on address fields, and send only confirmed answers (L-DQ-180).
- Keep the match rules exact and few, on keys the mapping prepares: *same number and same unit*, and *same address and same
  unit*. Add the other key with `nullIndicator: 2`: equal or missing joins, different blocks (L-MDM-158).
- No key field may be blank by accident: use a helper value (L-MDM-156).
- Then test the keys on real source records, by file, before any load (L-MDM-163). Invented records prove the rules; only real
  records prove the keys.
- Replace a value, never remove it (L-MDM-157).

## 10. Without a steward

Write a table: problem, where it is caught, what happens by itself, state. A rule is finished when it has an outcome and a
test, not when it raises a flag (L-MDM-165). One record: a check in MDM, so the next source wins. Many records compared: the
mapping.

## 11. The bulk road out

`Business 360 FEP source -> mapping -> taskflow -> MDMEgress process -> Egress job` (L-MDM-151). Prove it before the first real
load: data that cannot leave is not yours. Compare a sample with the record API. Encode business ids that hold `#` (L-MDM-152).

## 12. Test order that found the most

1. Each rule on files, against separate code, with planted faults.
2. Invented duplicates and near neighbours, in every region and type.
3. Match keys on real records, on files.
4. A few regions of real records in a test copy, exported and compared with today's data.
5. All regions. Then the gates of section 7.

Keep a second test copy whose match rules nobody edits: saving an entity can drop its match link (L-MDM-164).

# Lessons cited

* [L-CDI-339](../../lessons/cdi/L-CDI-339.md)
* [L-DQ-177](../../lessons/dq-profiling/L-DQ-177.md)
* [L-DQ-180](../../lessons/dq-profiling/L-DQ-180.md)
* [L-MDM-003](../../lessons/mdm/L-MDM-003.md)
* [L-MDM-008](../../lessons/mdm/L-MDM-008.md)
* [L-MDM-013](../../lessons/mdm/L-MDM-013.md)
* [L-MDM-027](../../lessons/mdm/L-MDM-027.md)
* [L-MDM-098](../../lessons/mdm/L-MDM-098.md)
* [L-MDM-132](../../lessons/mdm/L-MDM-132.md)
* [L-MDM-133](../../lessons/mdm/L-MDM-133.md)
* [L-MDM-134](../../lessons/mdm/L-MDM-134.md)
* [L-MDM-135](../../lessons/mdm/L-MDM-135.md)
* [L-MDM-136](../../lessons/mdm/L-MDM-136.md)
* [L-MDM-137](../../lessons/mdm/L-MDM-137.md)
* [L-MDM-138](../../lessons/mdm/L-MDM-138.md)
* [L-MDM-139](../../lessons/mdm/L-MDM-139.md)
* [L-MDM-140](../../lessons/mdm/L-MDM-140.md)
* [L-MDM-141](../../lessons/mdm/L-MDM-141.md)
* [L-MDM-142](../../lessons/mdm/L-MDM-142.md)
* [L-MDM-143](../../lessons/mdm/L-MDM-143.md)
* [L-MDM-144](../../lessons/mdm/L-MDM-144.md)
* [L-MDM-145](../../lessons/mdm/L-MDM-145.md)
* [L-MDM-146](../../lessons/mdm/L-MDM-146.md)
* [L-MDM-148](../../lessons/mdm/L-MDM-148.md)
* [L-MDM-150](../../lessons/mdm/L-MDM-150.md)
* [L-MDM-151](../../lessons/mdm/L-MDM-151.md)
* [L-MDM-152](../../lessons/mdm/L-MDM-152.md)
* [L-MDM-154](../../lessons/mdm/L-MDM-154.md)
* [L-MDM-155](../../lessons/mdm/L-MDM-155.md)
* [L-MDM-156](../../lessons/mdm/L-MDM-156.md)
* [L-MDM-157](../../lessons/mdm/L-MDM-157.md)
* [L-MDM-158](../../lessons/mdm/L-MDM-158.md)
* [L-MDM-159](../../lessons/mdm/L-MDM-159.md)
* [L-MDM-160](../../lessons/mdm/L-MDM-160.md)
* [L-MDM-161](../../lessons/mdm/L-MDM-161.md)
* [L-MDM-162](../../lessons/mdm/L-MDM-162.md)
* [L-MDM-163](../../lessons/mdm/L-MDM-163.md)
* [L-MDM-164](../../lessons/mdm/L-MDM-164.md)
* [L-MDM-165](../../lessons/mdm/L-MDM-165.md)
* [L-MDM-167](../../lessons/mdm/L-MDM-167.md)
