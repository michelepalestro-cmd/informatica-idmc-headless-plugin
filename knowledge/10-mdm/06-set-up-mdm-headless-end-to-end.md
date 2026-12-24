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
  are already in (L-MDM-098, L-MDM-144).
- Test every rule in the engine that will run it, against the whole value (L-MDM-146, L-DQ-177).

**Related:** [Runtime vs design](01-mdm-saas-runtime-vs-design.md) · [Records](02-mdm-records-ingest-search-export-cleanup.md) ·
[Modeling and match-merge](03-business-360-modeling-match-merge.md) · [Licensing](04-p360-vs-mdm-saas-licensing-notes.md) ·
[Mastering a table](05-mastering-a-table-repeatable-playbook.md) · [Lessons: MDM](lessons.md)

**Last verified:** 2026-12-24, one trial org, one custom entity, 300,000 test records. Steps marked *untested* were not run.

> **Summary.** Know the data, fix the licence questions, build the model from an exported template, set winners and rules,
> prove cleaning and matching on invented records, then load through a Data Integration mapping started by an MDM ingress
> job. 200,000 records loaded in 743 seconds; the load step has a large fixed cost, so few large jobs beat many small ones.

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
