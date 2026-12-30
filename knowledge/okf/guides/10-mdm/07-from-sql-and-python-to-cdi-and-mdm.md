---
type: "IDMC Guide"
title: "From SQL and Python to CDI and MDM"
description: "I have SQL, a stored procedure, Python, pandas or PySpark that cleans, matches and merges records. Which CDI, Data Quality or MDM feature replaces each line? What does each CDI transformation and each MDM feature look like as code? What should stay in code, and how do I prove the new version gives…"
tags: ["mdm", "guide"]
x-idmc-id: "G:10-mdm/07-from-sql-and-python-to-cdi-and-mdm"
x-idmc-source: "knowledge/10-mdm/07-from-sql-and-python-to-cdi-and-mdm.md"
generated: {"by": "idmc-mp/kb", "at": "2026-12-26"}
sources: [{"id": "source", "resource": "knowledge/10-mdm/07-from-sql-and-python-to-cdi-and-mdm.md", "title": "Source document (edit this, then rebuild)"}]
stale_after: "2027-04-25"
---

# From SQL and Python to CDI and MDM

**Answers:** I have SQL, a stored procedure, Python, pandas or PySpark that cleans, matches and merges records. Which CDI, Data Quality or MDM feature replaces each
line? What does each CDI transformation and each MDM feature look like as code? What should stay in code, and how do I
prove the new version gives the same answer?

**Read when:** moving a script, notebook, stored procedure or dbt model to CDI or MDM; explaining CDI or MDM to someone who
thinks in SQL or pandas; reviewing a mapping that is only a long source query.

**Key rules:**
- Translate rules, not lines. First write down what each rule decides, then place it (section 1).
- One record: Expression, Cleanse or a rule specification. Many records of a set: Aggregator, Joiner, Lookup. "Which records are
  the same thing, and which value wins, for years": MDM.
- Pasting the SQL into a Source query is not a translation: IDMC then only moves rows (L-MDM-081, L-DQ-004).
- Keep the old code as the twin. Compare every record and every field before the old code is switched off (section 9).
- NULL, empty text, sort order and regular expressions behave differently (section 8). A job can end as a success with wrong values.

**Related:** [Set up MDM headless](../../../10-mdm/06-set-up-mdm-headless-end-to-end.md) · [Mastering a table](../../../10-mdm/05-mastering-a-table-repeatable-playbook.md) ·
[Modeling and match-merge](../../../10-mdm/03-business-360-modeling-match-merge.md) · [Mapping design](../../../04-mappings/05-mapping-design-consolidation.md) ·
[DQ assets](../../../08-data-quality/01-dq-assets-rule-specs-cleanse-dictionaries-verifiers.md) ·
[Spec reference](../../../../toolkit/mapgen/docs/SPEC_REFERENCE.md) · [Lessons: MDM](../../../10-mdm/lessons.md)

**Last verified:** 2026-12-26 offline: the Python and SQL of section 2 give the same rows and the mapping spec builds (the test
suite repeats this). That example was not run in an org. Live evidence is in the lessons cited. Eight cited MDM lessons are past their
120-day review (L-MDM-013, L-MDM-019, L-MDM-022, L-MDM-026, L-MDM-029, L-MDM-031, L-MDM-042, L-MDM-044): re-probe them in an
MDM org before relying on them (`python3 toolkit/okf_tower/okf.py stale --domain mdm`, then `okf.py verify <id> --evidence ...`).

**State column:** *proven* = ran in a live org, see the lesson or the [mapping design](../../../04-mappings/05-mapping-design-consolidation.md) doc ·
*documented* = vendor material only · *reported* = seen in public code, not tried here · *untested* = exists in the designer, not yet built headless here.
In the MDM table a lesson id without a state means: read that lesson for its evidence. SQL and Python in the
tables show the idea; they are not drop-in equal. Vendor pages used are listed at the end.

---

## 1. Where does each rule go?

Ask in this order and stop at the first yes.

| Question about the rule | Place | Typical code it replaces |
|---|---|---|
| Does it only fetch, filter by scope or sort? | Source (short query, filter) | `SELECT cols FROM t WHERE region = ...` |
| Does it change one value using only its own record? | Expression, Cleanse, rule specification | `UPPER(TRIM(x))`, `re.sub`, `CASE` |
| Does it judge one value good or bad? | Rule specification, in the mapping or as an MDM check | `CHECK`, `assert`, `if not valid:` |
| Does it look something up in a list? | Lookup, dictionary, MDM reference data | `JOIN codes`, a Python `dict` |
| Does it compare many records (majority, median, count)? | Aggregator or Joiner, before MDM | `GROUP BY ... HAVING`, `groupby().transform()` |
| Does it say two records are the same thing? | MDM match model; without MDM, a match mapping | self-join, `ROW_NUMBER`, `rapidfuzz` |
| Does it say which value wins? | MDM source ranking and survivorship; without MDM, a sorted Aggregator | `COALESCE(crm.x, web.x)`, `sort_values().first()` |
| Does it keep ids, history or allow undo? | MDM | id tables, audit tables, `_backup` copies |
| Does it order steps, retry or schedule? | Taskflow, schedule, MDM job | cron, `subprocess`, `try/except` |
| None of these | keep it in code (section 7) | model training, one-off analysis |

MDM cannot run a rule that compares many records. Compute it in the mapping and send the result in as a field or a flag that
an MDM check reads (L-MDM-143, L-MDM-149).

**Two finish lines.** With an MDM licence, the mapping cleans and MDM matches and merges. Without one, mappings can do all of it,
but you own the ids, the history and the undo yourself. Call that result a trusted curated layer (L-MDM-052).

---

## 2. One script, three ways

Contacts arrive from two systems. Clean them, treat the same e-mail as the same person, trust CRM before WEB and newer before
older, and fill each field from the best record that has it.

### 2.1 Python

```python
import re

RANK = {"CRM": 1, "WEB": 2}                                      # which system we trust first

def clean(r):
    return {**r,
            "email": (r["email"] or "").strip().lower() or None,
            "phone": re.sub(r"[^0-9]", "", r["phone"] or "") or None,
            "name": re.sub(r"\s+", " ", r["name"] or "").strip() or None}

def master(rows):
    rows = [clean(r) for r in rows]
    review = [r for r in rows if not r["email"]]                 # no key: a person looks at it
    groups = {}
    for r in rows:
        if r["email"]:
            groups.setdefault(r["email"], []).append(r)          # match: same e-mail
    golden, xref = [], []
    for email, g in sorted(groups.items()):
        g.sort(key=lambda r: r["updated_at"], reverse=True)      # newest first...
        g.sort(key=lambda r: RANK[r["source"]])                  # ...within the trusted source
        first = lambda field: next((r[field] for r in g if r[field]), None)
        golden.append((email, first("name"), first("phone")))    # survivorship, field by field
        xref += [(r["source"], r["source_key"], email) for r in g]
    return golden, sorted(xref), sorted((r["source"], r["source_key"]) for r in review)
```

### 2.2 The same in SQL

```sql
CREATE VIEW cleaned AS
SELECT source, source_key, updated_at,
       NULLIF(LOWER(TRIM(email)), '') AS email,
       NULLIF(TRIM(name), '')         AS name,          -- inner double spaces need a regex function
       NULLIF(REPLACE(REPLACE(REPLACE(REPLACE(phone, '(', ''), ')', ''), '-', ''), ' ', ''), '') AS phone,
       CASE source WHEN 'CRM' THEN 1 WHEN 'WEB' THEN 2 ELSE 9 END AS src_rank
FROM contacts;

CREATE VIEW golden AS
SELECT k.email,
       (SELECT c.name  FROM cleaned c WHERE c.email = k.email AND c.name  IS NOT NULL
        ORDER BY c.src_rank, c.updated_at DESC LIMIT 1) AS name,
       (SELECT c.phone FROM cleaned c WHERE c.email = k.email AND c.phone IS NOT NULL
        ORDER BY c.src_rank, c.updated_at DESC LIMIT 1) AS phone
FROM (SELECT DISTINCT email FROM cleaned WHERE email IS NOT NULL) k;

CREATE VIEW xref AS
SELECT source, source_key, email FROM cleaned WHERE email IS NOT NULL;

CREATE VIEW review AS
SELECT source, source_key FROM cleaned WHERE email IS NULL;
```

### 2.3 The same as a CDI mapping

This is the plugin's mapping spec: `toolkit/mapgen/mapgen.py` turns it into a real mapping.

```json
{"name": "m_contacts_master",
 "description": "Clean contacts, one row per e-mail, best value per field, cross-reference and review list",
 "nodes": [
  {"type": "source", "name": "SRC_CONTACTS", "conn": "FF", "object": "contacts.csv",
   "fields": [["source", "STRING", 20], ["source_key", "STRING", 50], ["name", "STRING", 200],
              ["email", "STRING", 200], ["phone", "STRING", 50], ["updated_at", "STRING", 30]]},
  {"type": "expression", "name": "EXP_CLEAN", "fields": [
   {"name": "v_email", "type": "STRING", "prec": 200, "kind": "VARIABLE", "expr": "LOWER(LTRIM(RTRIM(email)))"},
   {"name": "v_phone", "type": "STRING", "prec": 50, "kind": "VARIABLE", "expr": "REG_REPLACE(phone, '[^0-9]', '')"},
   {"name": "v_name", "type": "STRING", "prec": 200, "kind": "VARIABLE", "expr": "LTRIM(RTRIM(REG_REPLACE(name, '\\s+', ' ')))"},
   {"name": "c_email", "type": "STRING", "prec": 200, "expr": "IIF(ISNULL(v_email) OR LENGTH(v_email) = 0, NULL, v_email)"},
   {"name": "c_phone", "type": "STRING", "prec": 50, "expr": "IIF(ISNULL(v_phone) OR LENGTH(v_phone) = 0, NULL, v_phone)"},
   {"name": "c_name", "type": "STRING", "prec": 200, "expr": "IIF(ISNULL(v_name) OR LENGTH(v_name) = 0, NULL, v_name)"},
   {"name": "src_rank", "type": "INTEGER", "expr": "DECODE(source, 'CRM', 1, 'WEB', 2, 9)"}]},
  {"type": "router", "name": "RTR_KEY", "groups": [["HAS_KEY", "NOT ISNULL(c_email)"]]},
  {"type": "sorter", "name": "SRT_BEST_FIRST", "keys": ["c_email", "src_rank", "-updated_at"]},
  {"type": "aggregator", "name": "AGG_SURVIVE", "groupBy": ["c_email"],
   "set": {"inputSorted": true}, "advanced": {"Sorted Input": "true"},
   "fields": [
    {"name": "g_name", "type": "STRING", "prec": 200, "expr": "FIRST(c_name, NOT ISNULL(c_name))"},
    {"name": "g_phone", "type": "STRING", "prec": 50, "expr": "FIRST(c_phone, NOT ISNULL(c_phone))"}]},
  {"type": "target", "name": "TGT_GOLDEN", "conn": "FF", "object": "golden.csv", "createTarget": true,
   "fields": [["c_email", "STRING", 200], ["g_name", "STRING", 200], ["g_phone", "STRING", 50]]},
  {"type": "target", "name": "TGT_XREF", "conn": "FF", "object": "xref.csv", "createTarget": true,
   "fields": [["source", "STRING", 20], ["source_key", "STRING", 50], ["c_email", "STRING", 200]]},
  {"type": "target", "name": "TGT_REVIEW", "conn": "FF", "object": "review.csv", "createTarget": true,
   "fields": [["source", "STRING", 20], ["source_key", "STRING", 50]]}],
 "links": [["SRC_CONTACTS", "EXP_CLEAN"], ["EXP_CLEAN", "RTR_KEY"], ["RTR_KEY.HAS_KEY", "SRT_BEST_FIRST"],
           ["SRT_BEST_FIRST", "AGG_SURVIVE"], ["AGG_SURVIVE", "TGT_GOLDEN"],
           ["RTR_KEY.HAS_KEY", "TGT_XREF"], ["RTR_KEY.DEFAULT1", "TGT_REVIEW"]]}
```

### 2.4 The same with MDM

Keep `SRC_CONTACTS` and `EXP_CLEAN`. Everything after them becomes configuration instead of code.

| In the script | In MDM | Watch |
|---|---|---|
| `RANK = {...}` | Source systems CRM and WEB, and a source ranking on `name` and `phone` | a field without its own ranking uses the entity's default order (L-MDM-160) |
| `source`, `source_key` | the source system and source primary key of each record | one load job per source: a source column in the file is ignored (L-MDM-162) |
| `groups[email]` | match model: an exact rule on `email` | test with groups of three and more, not pairs (L-MDM-141) |
| `email` used as the id | `businessId`, made by MDM or sent by you | an e-mail changes, an id must not; that was a weakness of the script |
| `first("name")` | the master record, calculated by MDM on every change | after a change of ranking, old records keep their winner until they are written again or a Reprocess Master Data job runs (section 6) |
| `xref` list | kept by MDM: read the contributing source records | route reported, not tried here (L-MDM-113) |
| `review` list | a check on `email`, or the mapping holds the record back | a flag alone is not an outcome (L-MDM-165) |
| run the script again | send only changed records under the same source key | the bulk load updates in place (L-MDM-140); a repeated single-record POST made new masters (L-MDM-022) |

What you no longer write in your own code: the id table, undo of a wrong merge, history, search, and the screen where a person decides.

---

## 3. SQL to CDI

| SQL | CDI | State | Watch |
|---|---|---|---|
| `SELECT a, b` | field list, link field rules | proven | declare every field with its type |
| `WHERE` on the source | Source filter or short query | proven | on some databases a literal aliased with the column's name switches the filter off (L-CDI-337) |
| `WHERE` on a calculated value | Filter | proven | test NULL yourself with `ISNULL` |
| `CASE WHEN` | `IIF`, `DECODE` in an Expression | proven | ran in the retail suite (`toolkit/mapgen/docs/RETAIL_SUITE.md`); idioms in L-CDI-103 |
| `CASE` that sends rows to different tables | Router | proven | a row goes to **every** group it fits, unlike `CASE`: write conditions that exclude each other. Rows that fit none go to `DEFAULT1`; if that is not connected they are dropped |
| `INNER JOIN` | Joiner `NORMAL` | proven | one source must not feed both sides unsorted (L-CDI-106) |
| `LEFT JOIN` | Joiner `MASTER_OUTER`, with the table to keep as **detail** | proven | `MASTER_OUTER` keeps all **detail** rows, `DETAIL_OUTER` all master rows. Make the smaller table the master |
| `FULL OUTER JOIN` | Joiner `FULL_OUTER` | proven | |
| `LEFT JOIN` to a small table | connected Lookup | proven | choose what happens on several matches: first, last, any, all, error |
| scalar subquery | unconnected Lookup `:LKP.NAME(key)` | proven | guard a NULL key (L-CDI-257) |
| `NOT EXISTS`, anti-join | Lookup, then Filter `ISNULL(lk_key)` | proven | L-CDI-092 |
| `GROUP BY`, `SUM`, `COUNT`, `MAX` | Aggregator | proven | the literal constant `SUM(NULL)` fails the run (TE_7002); NULL values in a port are skipped as in SQL. Aggregate a real port (L-CDI-299) |
| `HAVING` | Filter after the Aggregator | proven | |
| `DISTINCT` | Sorter with `distinct`, or Aggregator | proven | |
| `ORDER BY` | Sorter, or `ORDER BY` in the source | proven | |
| `ROW_NUMBER() ... = 1` | sorted Aggregator with `FIRST(value, condition)` | proven | also picks the best value per field (L-CDI-263) |
| top N per group | Rank | proven | `RANKINDEX` works like `RANK()`: ties get 1, 1, 3 (documented), so `RANKINDEX = 1` can be two rows |
| `LAG`, `ROW_NUMBER`, running total | Sorter, then Expression with variable ports | proven | test it on your runtime: one comparison with the previous row failed (L-CDI-258) |
| `LEAD`, `OVER (...)` written as a function | Expression with a window, in advanced or SQL ELT mode | fails in a standard mapping | it imports as valid, then stops at the start (`toolkit/mapgen/docs/PROBES.md`); for `LEAD`, sort the other way and use variable ports |
| `UNION ALL` | Union | proven | it does not remove duplicates; `UNION` needs a Sorter with `distinct` after it |
| `UNPIVOT` | Normalizer | mixed | a small one worked (`toolkit/mapgen/docs/PROBES.md`), larger ones failed at run time; Expressions into a Union worked (L-CDI-236) |
| `PIVOT` | Aggregator with `MAX(IIF(code = 'A', value, NULL))` | proven parts | |
| `INSERT`, `UPDATE`, `DELETE` | Target operation | proven | |
| `MERGE` | Target `Upsert`, or `Data Driven` with `DD_INSERT`, `DD_UPDATE`, `DD_DELETE` | proven | it writes every mapped field, also NULLs (L-CDI-167) |
| `TRUNCATE` then `INSERT` | Target truncate | proven | the setting differs by connector (L-CDI-331) |
| sequence, `IDENTITY` | Sequence | proven | |
| `CREATE FUNCTION` | mapplet or rule specification | proven | |
| `CREATE PROCEDURE` | mapping plus taskflow; or Pre SQL / Post SQL that calls it | proven | a call keeps the logic outside IDMC (L-CDI-239) |
| CTEs, temp tables | the next transformation | proven | a stage table only when two mappings share it |
| `:param`, `{{ var }}` | in-out parameter `$$name` | proven | not replaced inside quotes in an Expression (L-CDI-265) |
| `WHERE updated_at > last_run` | in-out parameter with `SETMAXVARIABLE` | proven | example: `toolkit/mapgen/examples/combos/m_ex_combo_watermark.json` |
| slowly changing dimension | Lookup, hash in an Expression, Router, two Targets | proven | the retail suite's `m_ex_price_scd2` ran in an org and matched an independent query row by row (`toolkit/mapgen/docs/RETAIL_SUITE.md`, S07); the seven-step recipe L-CDI-107 is documented; one-table variant `toolkit/mapgen/examples/combos/m_ex_combo_scd2.json` |
| running inside the database | SQL ELT (pushdown) | proven within one warehouse family | cleanse, verify and deduplicate never push down (L-CDI-305) |

### 3.1 Stored procedures: cursors, loops, transactions

A procedure that walks rows one at a time becomes a set-based mapping: the loop body is applied to every row by the
transformations in section 3. Translate what each step decides, not the loop.

| Procedure code | IDMC | State |
|---|---|---|
| `DECLARE c CURSOR ... FETCH ... LOOP` with per-row logic | the loop body as Expression, Lookup and Router over all rows | proven parts: each row of section 3 is proven; this rewrite as a whole is *untested* here |
| a cursor that updates the row it read | Target `Update` or `Upsert` on the key | proven (L-CDI-167) |
| a running value carried from row to row | Sorter, then Expression variable ports | proven, test it on your runtime (L-CDI-258) |
| `WHILE` until nothing changes (hierarchies, convergence) | no loop inside a mapping: MDM hierarchies, or run the mapping again from a taskflow until a count is 0 | hierarchy *documented* (section 6); the taskflow loop *untested* here |
| dynamic SQL, `EXEC(@sql)` | one mapping with in-out parameters (L-CDI-293), or keep the call in Pre SQL / Post SQL | proven; a call keeps the logic outside IDMC (L-CDI-239) |
| `TRY ... CATCH`, `RAISERROR` | Router to an error target with the raw record and the reason (L-CDI-108); `ERROR()` skips a row, `ABORT()` stops the run | reference design; `ERROR` / `ABORT` *documented* |
| `BEGIN TRAN ... COMMIT` over several tables | a mapping does not commit several targets as one transaction: write to stage tables, check, then load | *untested* here; plan for a partly loaded run |

## 4. Python to CDI

| Python or pandas | CDI | State |
|---|---|---|
| `pd.read_csv`, `read_sql`, `requests.get` | Source with a connection | proven for files and databases |
| `df.to_csv`, `to_sql` | Target | proven |
| `df["c"] = f(df["a"])` | Expression output port | proven |
| a helper variable inside a function | Expression variable port (an output port cannot read another output port, L-CDI-105) | proven |
| `df[df.x > 0]`, `continue` | Filter; use a Router when the other rows matter | proven |
| `if / elif / else` on a row | Router whose conditions exclude each other, or a branch number from one `DECODE(TRUE, ...)` and a group per number | proven parts |
| `df.merge(other, how=...)` | Joiner or Lookup | proven |
| `d.get(key, default)` | Lookup plus `IIF(ISNULL(lk_v), default, lk_v)`; a short fixed list fits in `DECODE` | proven |
| `groupby().agg()` | Aggregator | proven |
| `groupby().transform()` | Aggregator, then a sorted Joiner back to the rows | proven |
| `sort_values().drop_duplicates()` | Sorter, then sorted Aggregator with `FIRST` | proven |
| `pd.concat` | Union | proven |
| `melt`, `explode` | Normalizer, or Expressions into a Union (L-CDI-236) | see section 3 |
| `hashlib.md5` | `MD5()` | proven |
| `re.sub`, `re.fullmatch`, a group | `REG_REPLACE`, `REG_MATCH`, `REG_EXTRACT` | proven, traps in section 8 |
| `Faker`, masking code | Data Masking | proven |
| `rapidfuzz`, `jellyfish`, `recordlinkage` | Deduplicate, or MDM fuzzy match | section 5, section 6 |
| `usaddress`, a geocoding call | Verifier or the address service | section 5 |
| `json.loads`, `xml.etree` | Hierarchy Parser, Structure Parser | parser *untested*, structure model proven |
| any custom function | Java or Python transformation | Java proven for one API call (L-DQ-132); Python *untested* |
| `for region in regions:` | one mapping with a parameter, never a copy per region (L-CDI-293) | proven |
| `logging`, a run id | session log, `$CurrentTaskId`, `$CurrentRunId` (L-CDI-265) | proven |
| `try: ... except: errors.append(r)` | Router to an error target that keeps the raw record and the reason (L-CDI-108) | reference design |

### 4.1 Functions

| SQL | Python | CDI expression |
|---|---|---|
| `COALESCE(x, 'n')` | `x if x is not None else "n"` | `IIF(ISNULL(x), 'n', x)` |
| `NULLIF(x, '')` | `x or None` | `IIF(LENGTH(x) = 0, NULL, x)` |
| `TRIM(x)` | `x.strip()` | `LTRIM(RTRIM(x))` |
| `INITCAP(x)` | `x.title()` | `INITCAP(x)` (turns McDonald into Mcdonald, L-CDI-104) |
| `CONCAT(a, b)` | `a + b` | `a \|\| b` (a NULL operand counts as empty text; NULL only when every operand is NULL, L-CDI-212) |
| `SUBSTRING(x, 1, 5)` | `x[:5]` | `SUBSTR(x, 1, 5)` (starts at 1) |
| `LPAD(x, 5, '0')` | `x.zfill(5)` | `LPAD(x, 5, '0')` |
| `CAST(x AS DATE)` | `datetime.strptime(x, "%Y-%m-%d")` | `TO_DATE(x, 'YYYY-MM-DD')`, guarded by `IS_DATE` |
| `d - INTERVAL '1 day'` | `d - timedelta(days=1)` | `ADD_TO_DATE(d, 'DD', -1)` (not `DATEADD`: the generator's lint rejects it) |
| `CURRENT_TIMESTAMP` | `datetime.now()` | `SYSTIMESTAMP()` |

### 4.2 PySpark and Spark SQL

A PySpark job maps the same way as pandas (the rows above); `spark.sql(...)` maps as SQL (section 3). Rows that say *as pandas*
carry the pandas evidence; nothing in this table was run as a PySpark migration here.

| PySpark | CDI | State |
|---|---|---|
| `withColumn`, `F.when().otherwise()`, `F.coalesce` | Expression with `IIF` / `DECODE`, `IIF(ISNULL(x), d, x)` | as pandas |
| `filter`, `where` | Filter, or a Router when the other rows matter | as pandas |
| `join(other, on, how)` | Joiner or Lookup; NULL keys never match, in Spark as in a Joiner | as pandas |
| `groupBy().agg()` | Aggregator | as pandas |
| `Window.partitionBy().orderBy()` with `row_number() == 1` | sorted Aggregator with `FIRST`, or Rank | as SQL `ROW_NUMBER` (section 3) |
| `F.lag`, `F.lead` | Sorter, then Expression variable ports (for `lead`, sort the other way) | as SQL (section 3) |
| `dropDuplicates(subset)` | Sorter, then sorted Aggregator with `FIRST` | as pandas. Spark keeps an arbitrary row: write the rule for which row wins first, or the twin comparison (section 9) cannot agree |
| `union`, `unionByName` | Union | as pandas. `union` pairs columns by position, `unionByName` by name; a Union pairs the fields you link |
| `explode` | Normalizer, or Expressions into a Union (L-CDI-236) | see section 3 |
| a Python or pandas UDF | Expression, or a Java transformation | Java proven for one call (L-DQ-132); Python transformation *untested* |
| `df.write.mode("overwrite")`, `mode("append")` | Target with truncate, or Insert | as pandas (truncate setting differs by connector, L-CDI-331) |
| Delta `MERGE INTO` | Target `Upsert` or `Data Driven` | as SQL `MERGE` (section 3) |
| `cache()`, `repartition()`, `broadcast()` | nothing to translate: the runtime plans the work | |
| the whole job stays on Databricks | SQL ELT (pushdown) to Databricks | *untested* here: pushdown is proven only within BigQuery (L-CDI-202, L-CDI-305) |

---

## 5. The other way round: every CDI and Data Quality step as code

All 38 transformations of Informatica's list are here, the Data Quality ones in the second table (list read 2026-12-26). **Modes:** A = also in
advanced mode, E = also in SQL ELT mode. A step without E keeps the mapping from running wholly inside the database.

| Transformation | What it is in SQL or Python | Modes | State |
|---|---|---|---|
| Source, Target | `SELECT`, `INSERT` / `MERGE`; `read_*`, `to_*` | A E | proven |
| Expression | calculated columns; a function on one row | A E | proven |
| Filter | `WHERE`; `df[mask]` | A E | proven |
| Router | several separate `INSERT ... WHERE`; several `if`, not `elif` | A E | proven |
| Sorter | `ORDER BY`, `DISTINCT`; `sort_values` | A E | proven |
| Aggregator | `GROUP BY`; `groupby` | A E | proven |
| Joiner | `JOIN`; `merge` | A E | proven |
| Lookup | `LEFT JOIN` or scalar subquery; `dict.get` | A E | proven |
| Union | `UNION ALL`; `concat` | A E | proven |
| Rank | top N by `RANK()`; `nlargest` per group | A E | proven |
| Sequence | `NEXTVAL`; `itertools.count` | A E | proven |
| Normalizer | `UNPIVOT`; `melt` | A E | mixed, see section 3 |
| Mapplet, with its Input and Output | a function or view used by several queries | A | proven |
| Data Masking | masking functions; `Faker` | | proven |
| SQL | a stored procedure, function or query called from the flow | | a generated one failed at run time (`toolkit/mapgen/docs/PROBES.md`) |
| Java | custom code on each row | A | proven once (L-DQ-132) |
| Python | custom code on each row | A only | untested |
| Hierarchy Parser | `JSON_TABLE`; `json.loads` into rows | | untested |
| Hierarchy Builder | `JSON_OBJECT`; rows into `json.dumps` | | untested |
| Hierarchy Processor | both directions, and JSON to JSON | A | untested |
| Structure Parser | a hand-written parser for logs or documents | A | proven with a designer-built mapping (L-CDI-275) |
| Web Services | `requests.post` per row | | documented |
| Data Services | a ready-made parser for industry formats such as HL7 or EDI | | documented |
| Access Policy | row and column security: a view with `WHERE user_may_see(...)` and masked columns | | documented |
| Transaction Control | `COMMIT` or `ROLLBACK` at chosen rows | | untested |
| Velocity | a template (such as Jinja2) that turns JSON or XML into other text | | untested |
| Chunking | split long text into pieces | A only | untested |
| Vector Embedding | `model.encode(text)` | A only | untested |
| Machine Learning | `model.predict(row)` | A only | documented |

Data Quality steps, and what surrounds a mapping:

| Step | What it is in SQL or Python | State |
|---|---|---|
| Rule Specification (A) | `CASE` that returns valid / invalid; a tested `validate()` | proven |
| Cleanse with a dictionary (A) | `REPLACE` chains or a mapping table; `dict` of word to standard word | proven; it found 1.6 % more duplicates than a plain key (L-DQ-166) |
| Parse, Labeler (A) | regular expressions that split or tag text | untested |
| Verifier, address service | no SQL equal; a paid address API | proven; keep a corrected address only when house number and street stay the same (L-DQ-180) |
| Deduplicate (A) | self-join with a similarity score; `recordlinkage` plus clusters | proven; it is not MDM (L-DQ-164) |
| Dictionary | a code table; a `dict` or `set` | proven |
| Data Profiling | `COUNT(DISTINCT)`, NULL counts; `df.describe()` | proven |
| Scorecard | a table of pass rates per rule and day | proven |
| Mapping task, dynamic mapping task | one configured run; a loop over a table of parameters | proven; dynamic task run *documented* (L-CDI-327) |
| Taskflow | `main()` that calls steps in order | linear taskflow proven (L-CDI-069) |
| Schedule | cron | proven (L-CDI-075) |
| Database ingestion, CDC | `WHERE updated_at > ...` loops, triggers | see [CDC](../../../06-cdc-ingestion/README.md) |

---

## 6. The other way round: every MDM feature as code

| MDM feature | What you would write in SQL or Python | State and lesson |
|---|---|---|
| **Model** | | |
| Business entity | `CREATE TABLE customer`; a dataclass | proven L-MDM-132; no dot in its id, L-MDM-134 |
| Field group (a list under a record) | child table with a foreign key; list of dicts | proven L-MDM-150, L-MDM-154 |
| Reference data | code tables and crosswalks | object clone proven L-MDM-013; search route L-MDM-026 |
| Relationship | link table `(from_id, to_id, type)` | proven, about 3 a second: L-MDM-159 |
| Hierarchy | `parent_id` and a recursive CTE | documented |
| **Records** | | |
| Source system | a `source` column with a fixed list | proven L-MDM-162 |
| Source record and cross-reference | table `xref(source, source_key, master_id)` | reported L-MDM-113 |
| Business id | an id table that never reuses an id | proven L-MDM-140 |
| **Quality** | | |
| Enrichment (cleaning on entry) | `BEFORE INSERT` trigger; `clean(record)` | proven L-MDM-144 |
| Validation rule | `CHECK` with a severity instead of a refusal | proven L-MDM-147, L-MDM-153 |
| Trust downgrade | `LEAST(trust, downgraded_trust)` when a value fails its check | proven L-MDM-143; a minimum, maximum or decay rule on the same field goes first (documented) |
| **Match** | | |
| Exact match rule | `JOIN ... ON a.key = b.key` | proven L-MDM-156 |
| Equal, or missing, but not different | `(a.k = b.k OR a.k IS NULL OR b.k IS NULL)` | proven for a value missing on the stored record, `nullIndicator` 2: L-MDM-158 |
| Must differ | `a.k <> b.k` | L-MDM-158 |
| Fuzzy match rule | `similarity(a.name, b.name) > 0.9`; `rapidfuzz` | documented; name populations are made for people and organizations, L-MDM-044 |
| Candidate selection (match keys) | a blocking column, so that not every pair is compared | L-MDM-142, L-MDM-124; by default at most 10,000 candidates per record (documented) |
| Order of the match rules | `if rule1: ... elif rule2: ...` | documented: a pair stops at the first rule it meets, and source records are compared, not masters, L-MDM-168 |
| Search Match | run the rule for one record and print the hits | proven L-MDM-156 |
| **Merge and winners** | | |
| Merge | union-find over the pairs, then one id per cluster | proven; check groups of three, L-MDM-141; after the first run a master can have at most 1,000 members (documented) |
| Join and split by hand | `UPDATE xref SET master_id = ...` and hope for a backup | proven L-MDM-155 |
| Source ranking | `ORDER BY rank` per field, then `FIRST_VALUE` | proven L-MDM-149, L-MDM-160 |
| Newest wins | `ORDER BY source_updated DESC` | documented: the third step, after rules and ranking |
| Decay rule | trust falls from a maximum to a minimum over a period: `hi - (hi - lo) * min(age / period, 1)` (the linear pattern; two curved ones exist) | documented |
| Minimum, maximum rule | `MIN(x)`, `MAX(x)` | documented; with decay, these are the only three rule types |
| Block survivorship | keep the whole row of the winner, not field by field | proven L-MDM-150; the default for a field group, and it overrides rules on its fields |
| Deduplication inside a field group | `DISTINCT ON (type, value)` | documented: runs before rules and ranking, ignores upper and lower case; a fixed key per entry is proven L-MDM-161 |
| **People** | | |
| A person's edit wins | `COALESCE(manual_value, computed_value)` | documented: rank the source "Informatica Customer 360" first, or edits lose |
| Steward task for unsure pairs | `WHERE score BETWEEN 0.7 AND 0.9` into a sheet | reported L-MDM-108 |
| Approval workflow | a status column and an e-mail | reported L-MDM-110 |
| Business event | a trigger on create, update, delete, merge or unmerge | documented |
| History | audit table filled by triggers | anonymize route reported L-MDM-116; for "as known on a date" keep events, L-MDM-129 |
| **Use** | | |
| Search | `LIKE`, a full-text index | proven L-MDM-025; more filters reported L-MDM-118 |
| Record API | a small web service over the table | write proven L-MDM-019; other reads and PATCH reported L-MDM-113, L-MDM-114 |
| Soft delete, restore | `is_deleted = 1` | delete observed L-MDM-029; restore reported L-MDM-114 |
| Ingress job (bulk in) | `COPY` plus your whole pipeline | proven, 200,000 records in 743 s: L-MDM-139 |
| Egress job (bulk out) | `SELECT * FROM golden` to a file | proven, 276,222 records in 312 s: L-MDM-151; can also export source records, match pairs, links, or only changes (documented) |
| Match and merge job | the nightly dedupe script | proven L-MDM-133 |
| Match only, merge only, reset match | a dry run that writes the pairs; the merge step; clearing the pairs that are not merged yet | documented |
| Generate merge tasks job | grouping the unsure pairs into one review task each | documented |
| Reprocess master data job | recalculating the golden table after `RANK` changed | documented L-MDM-167 |
| Recover a failed job | rerun of only the rows that were not processed | documented |
| Publish business events job | an outbox table read by other systems | documented |
| Process hierarchies job | refresh of the table a recursive CTE filled | documented |
| Search index and match key job | `REINDEX`; filling the blocking column again | L-MDM-031, L-MDM-104; run it after a change of the search or match settings (documented) |

### 6.1 How MDM picks the winner, as one query

Informatica documents this order (*documented*: vendor help and slides, not tried in an org here, L-MDM-166, L-MDM-167): (1) a survivorship rule on the field, (2) source ranking, (3) the source's last update date, (4) the
last update in MDM, (5) the newest record in MDM. Each step is used only when the one before is a tie. For a field without a rule:

```sql
-- winner:
SELECT master_id, value FROM (
  SELECT master_id, value,
         ROW_NUMBER() OVER (PARTITION BY master_id
                            ORDER BY failed_check,           -- a failed check lowers the trust of a value
                                     src_rank,               -- source ranking, 1 = most trusted
                                     source_updated DESC,    -- when the source changed it
                                     mdm_updated DESC,       -- when MDM received the change
                                     mdm_created DESC) AS n
  FROM source_values
  WHERE value IS NOT NULL)
WHERE n = 1;
```

It is a model for reading the configuration, not the engine: `failed_check` assumes a downgrade large enough to fall below every other
source, and a value removed on purpose behaves differently (L-MDM-157). Three things follow:

- Two sources with the same rank are decided by the source's own update date. Send that date; without it, the load order decides.
- A minimum or maximum rule goes before the ranking **and** before a trust downgrade. A bad value such as year 0 can then win a
  minimum. Use a check with a ranking for such fields, or refuse the bad value before the load.
- For relationship attributes the most recently updated value wins; ranking is not used (documented).

---

## 7. What stays in SQL or Python

- **Full rebuilds of very large tables.** Set-based SQL wrote 124,000 to 660,000 rows a second; mappings without pushdown 1,100 to
  18,000 (L-MDM-085). Let IDMC process the changed records.
- **Rules over the whole population** that the warehouse does best (medians per region, a source trusted only where others agree).
  Compute them there and send the result as a field.
- **Model training and analysis.** CDI can move the data; it is not a notebook.
- **The twin.** The old code stays as the independent check (L-DQ-178).
- **Calls to the REST APIs** that create and start IDMC assets: `toolkit/lib/` is Python too.

Say this openly to the user. A small script that runs once, for one source, has no need for MDM.

---

## 8. Where a word-for-word translation gives a different answer

| In code | In CDI or MDM | Do this | Lesson |
|---|---|---|---|
| `x = ''` is true for empty text | an empty text field from a file is NULL, so the test is not true | test `ISNULL(x)` first | L-CDI-340 |
| pandas `merge` joins missing keys to each other | a Joiner, like SQL, never matches NULL to NULL (documented) | send rows without a key to their own path; a default value in both keys would join strangers | L-CDI-341 |
| `elif` stops at the first hit | a Router sends the row to every group it fits, so counts go up (documented; used on purpose in `toolkit/mapgen/examples/retail/m_ex_price_scd2.json`) | conditions that exclude each other | L-CDI-341 |
| `MIN(price)` after a filter on bad rows | a minimum rule goes before the trust downgrade | section 6.1 | L-MDM-166 |
| a missing key is just a value in a `dict` | an exact MDM rule misses records with a blank field | match on a helper field that is never blank | L-MDM-156 |
| `"NONE-123"` as stand-in key | the fuzzy index finds all stand-ins alike: 353 million pairs | leave it empty, or use a short fixed word | L-MDM-142 |
| `re.search` finds a part | `REG_EXTRACT` must match the whole value | end the pattern with `.*` | L-CDI-246 |
| `re.sub(..., r"\1")` | `$1` works inside MDM, but a mapping writes it as text | use look-behind and look-ahead | L-DQ-177 |
| `strptime` raises an error | a text date in the wrong format becomes NULL or drops the row, and the job ends with a warning | convert with `TO_DATE`; compare row counts per target | L-CDI-339 |
| one `CASE` picks a source by record type | MDM has one ranking per field | a check that fails the impossible value | L-MDM-143 |
| `del record["phone"]` | removing a source's value can blank the master for good | replace the value instead | L-MDM-157 |
| a rerun applies the new rule to old rows | cleaning applies only when a record is written; ranking also, unless the Reprocess Master Data job is run (documented, not tried here) | set the rules first, then load | L-MDM-098, L-MDM-167 |
| pair by pair merge | groups end with several winners | build the group first, then choose per field | L-MDM-126 |
| fill only the empty fields | an old value beats a newer one | rank per field, then newest | L-MDM-125 |
| `SUM` over duplicates | counts twice | `MAX`, or one consolidated value | L-MDM-042 |
| keys tested on invented rows | split 25 % of real entities | test the keys on real records, on files, before the load | L-MDM-163 |

---

## 9. The move, step by step

1. **Inventory.** List every rule in the code: what it reads, what it decides, which records it touches. Include `WHERE` clauses,
   hard-coded lists, `except: pass` and manual fixes.
2. **Place** each rule with section 1. Write it in a table: rule, today's line, new place, test, state. Ask the owner about
   every rule nobody can explain; do not carry it over silently.
3. **Freeze the twin.** Save the code, one input sample with every record type and planted faults, and its output.
4. **Build the cleaning** mapping first (`toolkit/mapgen`), from file to file. Compare every field of every row with the twin.
5. **Match keys on real records**, on files: how many entities are split, how many are joined wrongly (L-MDM-163).
6. **Model MDM** (or build the sorted Aggregator), rank the sources, add the match model. Follow
   [06](../../../10-mdm/06-set-up-mdm-headless-end-to-end.md) and its gates.
7. **Compare winners** field by field. Explain each difference as one of three: a bug in the new version, a bug in the old code,
   or a rule that was changed on purpose and accepted by the owner.
8. **Run both** for a few cycles. Count agreement per field, not only rows.
9. **Switch the readers**, keep the old ids as aliases (L-MDM-127), then retire the script. Keep its output and the way back.

**Done means:** every rule has a place or a written reason, every difference is explained, and removing the transformations
would break the result. If it would not, the logic is still in the query (L-MDM-081).

---

## Vendor pages used

Read 2026-12-26 on Informatica's online help; the main documentation site refuses automated reading.

- [All transformation types and modes](https://onlinehelp.informatica.com/IICS/prod/CDI/en/jj-cloud-transformations/Transformation_types.html) · [Join type](https://onlinehelp.informatica.com/IICS/prod/CDI/en/jj-cloud-transformations/Join_type.html) ·
  [Join condition](https://onlinehelp.informatica.com/IICS/prod/CDI/en/jj-cloud-transformations/Join_condition.html) · [Rank index](https://onlinehelp.informatica.com/IICS/prod/CDI/en/jj-cloud-transformations/Rank_transformation_fields.html) ·
  [Router groups](https://onlinehelp.informatica.com/IICS/prod/CDI/en/jj-cloud-transformations/Working_with_groups.html)
- [Survivorship rule types](https://onlinehelp.informatica.com/IICS/prod/b360/en/gg-b360-configure-survivorship/Step_3_Configure_survivorship_rules.html) ·
  [Rules and guidelines](https://onlinehelp.informatica.com/IICS/prod/b360/en/gg-b360-configure-survivorship/Rules_and_guidelines_for_survivorship.html) · [Block survivorship](https://onlinehelp.informatica.com/IICS/prod/b360/en/gg-b360-configure-survivorship/Block_survivorship.html) ·
  [Deduplication criteria](https://onlinehelp.informatica.com/IICS/prod/b360/en/gg-b360-configure-survivorship/Deduplication_criteria.html) ·
  [Order of execution](https://onlinehelp.informatica.com/IICS/dev/b360/en/gg-b360-configure-survivorship/Order_of_execution_for_survivorship_configuration.html)
- Vendor webinar slides: [Business 360 Console, part 2](https://www.informatica.com/content/dam/informatica-com/techtuesdays-slides-pdf/Design%20and%20Development%20-%20Business%20360%20Console%20-%20Part%202.pdf)
  (January 2025: match limits, events, job types) ·
  [Survivorship in MDM SaaS](https://www.informatica.com/content/dam/informatica-com/techtuesdays-slides-pdf/Comprehensive%20Overview%20of%20Data%20Survivorship%20in%20MDM%20SaaS.pdf) (May 2024). They are older than
  the help pages: check limits in your org. The slides say minimum and maximum work in field groups only; the help page also shows
  them on fields.

# Lessons cited

* [L-CDI-069](../../lessons/cdi/L-CDI-069.md)
* [L-CDI-075](../../lessons/cdi/L-CDI-075.md)
* [L-CDI-092](../../lessons/cdi/L-CDI-092.md)
* [L-CDI-103](../../lessons/cdi/L-CDI-103.md)
* [L-CDI-104](../../lessons/cdi/L-CDI-104.md)
* [L-CDI-105](../../lessons/cdi/L-CDI-105.md)
* [L-CDI-106](../../lessons/cdi/L-CDI-106.md)
* [L-CDI-107](../../lessons/cdi/L-CDI-107.md)
* [L-CDI-108](../../lessons/cdi/L-CDI-108.md)
* [L-CDI-167](../../lessons/cdi/L-CDI-167.md)
* [L-CDI-202](../../lessons/cdi/L-CDI-202.md)
* [L-CDI-212](../../lessons/cdi/L-CDI-212.md)
* [L-CDI-236](../../lessons/cdi/L-CDI-236.md)
* [L-CDI-239](../../lessons/cdi/L-CDI-239.md)
* [L-CDI-246](../../lessons/cdi/L-CDI-246.md)
* [L-CDI-257](../../lessons/cdi/L-CDI-257.md)
* [L-CDI-258](../../lessons/cdi/L-CDI-258.md)
* [L-CDI-263](../../lessons/cdi/L-CDI-263.md)
* [L-CDI-265](../../lessons/cdi/L-CDI-265.md)
* [L-CDI-275](../../lessons/cdi/L-CDI-275.md)
* [L-CDI-293](../../lessons/cdi/L-CDI-293.md)
* [L-CDI-299](../../lessons/cdi/L-CDI-299.md)
* [L-CDI-305](../../lessons/cdi/L-CDI-305.md)
* [L-CDI-327](../../lessons/cdi/L-CDI-327.md)
* [L-CDI-331](../../lessons/cdi/L-CDI-331.md)
* [L-CDI-337](../../lessons/cdi/L-CDI-337.md)
* [L-CDI-339](../../lessons/cdi/L-CDI-339.md)
* [L-CDI-340](../../lessons/cdi/L-CDI-340.md)
* [L-CDI-341](../../lessons/cdi/L-CDI-341.md)
* [L-DQ-004](../../lessons/dq-profiling/L-DQ-004.md)
* [L-DQ-132](../../lessons/dq-profiling/L-DQ-132.md)
* [L-DQ-164](../../lessons/dq-profiling/L-DQ-164.md)
* [L-DQ-166](../../lessons/dq-profiling/L-DQ-166.md)
* [L-DQ-177](../../lessons/dq-profiling/L-DQ-177.md)
* [L-DQ-178](../../lessons/dq-profiling/L-DQ-178.md)
* [L-DQ-180](../../lessons/dq-profiling/L-DQ-180.md)
* [L-MDM-013](../../lessons/mdm/L-MDM-013.md)
* [L-MDM-019](../../lessons/mdm/L-MDM-019.md)
* [L-MDM-022](../../lessons/mdm/L-MDM-022.md)
* [L-MDM-025](../../lessons/mdm/L-MDM-025.md)
* [L-MDM-026](../../lessons/mdm/L-MDM-026.md)
* [L-MDM-029](../../lessons/mdm/L-MDM-029.md)
* [L-MDM-031](../../lessons/mdm/L-MDM-031.md)
* [L-MDM-042](../../lessons/mdm/L-MDM-042.md)
* [L-MDM-044](../../lessons/mdm/L-MDM-044.md)
* [L-MDM-052](../../lessons/mdm/L-MDM-052.md)
* [L-MDM-081](../../lessons/mdm/L-MDM-081.md)
* [L-MDM-085](../../lessons/mdm/L-MDM-085.md)
* [L-MDM-098](../../lessons/mdm/L-MDM-098.md)
* [L-MDM-104](../../lessons/mdm/L-MDM-104.md)
* [L-MDM-108](../../lessons/mdm/L-MDM-108.md)
* [L-MDM-110](../../lessons/mdm/L-MDM-110.md)
* [L-MDM-113](../../lessons/mdm/L-MDM-113.md)
* [L-MDM-114](../../lessons/mdm/L-MDM-114.md)
* [L-MDM-116](../../lessons/mdm/L-MDM-116.md)
* [L-MDM-118](../../lessons/mdm/L-MDM-118.md)
* [L-MDM-124](../../lessons/mdm/L-MDM-124.md)
* [L-MDM-125](../../lessons/mdm/L-MDM-125.md)
* [L-MDM-126](../../lessons/mdm/L-MDM-126.md)
* [L-MDM-127](../../lessons/mdm/L-MDM-127.md)
* [L-MDM-129](../../lessons/mdm/L-MDM-129.md)
* [L-MDM-132](../../lessons/mdm/L-MDM-132.md)
* [L-MDM-133](../../lessons/mdm/L-MDM-133.md)
* [L-MDM-134](../../lessons/mdm/L-MDM-134.md)
* [L-MDM-139](../../lessons/mdm/L-MDM-139.md)
* [L-MDM-140](../../lessons/mdm/L-MDM-140.md)
* [L-MDM-141](../../lessons/mdm/L-MDM-141.md)
* [L-MDM-142](../../lessons/mdm/L-MDM-142.md)
* [L-MDM-143](../../lessons/mdm/L-MDM-143.md)
* [L-MDM-144](../../lessons/mdm/L-MDM-144.md)
* [L-MDM-147](../../lessons/mdm/L-MDM-147.md)
* [L-MDM-149](../../lessons/mdm/L-MDM-149.md)
* [L-MDM-150](../../lessons/mdm/L-MDM-150.md)
* [L-MDM-151](../../lessons/mdm/L-MDM-151.md)
* [L-MDM-153](../../lessons/mdm/L-MDM-153.md)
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
* [L-MDM-165](../../lessons/mdm/L-MDM-165.md)
* [L-MDM-166](../../lessons/mdm/L-MDM-166.md)
* [L-MDM-167](../../lessons/mdm/L-MDM-167.md)
* [L-MDM-168](../../lessons/mdm/L-MDM-168.md)
