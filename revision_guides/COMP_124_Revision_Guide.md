# COMP 124 — Database Management Systems 1
## Past-Paper Revision Guide (Kabarak University)

**Source:** 9 unique papers found in `COMP_124/` (10 files, 1 exact duplicate). Spans **Aug 2018 → Aug 2024**, six years of sittings, cross-listed under several codes (COMP124/COSF126/COSF213/COMP213/COMP121/BBIT121/INTE121/COMP314) because the unit is shared across CS, IT, Telecom, Security & Forensics, BBIT and Actuarial cohorts. Same lecturer's question bank recycles across most codes — the code on the paper does not change what's asked.

Papers are labelled **P1–P9** below, chronological:

| Label | Date sat | Code(s) on paper | Source file |
|---|---|---|---|
| P1 | Aug 2018 | COMP124/INTE121 | `COMP 124 INTE 121 FUNDAMENTALS OF DATABASE MANAGEMENT SYSTEM - kabarak university.docx` |
| P2 | 10/02/2021 (Sem 3, 2020) | COMP124/COSF213 | `COMP 124 COSF 213 DATABASE MANAGEMENT SYSTEM 1 - kabarak university.docx` |
| P3 | 12/04/2021 (Sem 2, 2020/21) | COMP124/COSF126 | `COMP 124 COSF 126 DATABASE MANAGEMENT SYSTEM 1 - kabarak university.docx` *(and its exact duplicate `...(1).docx`)* |
| P4 | 16/08/2021 (Sem 2, 2021) | COMP124/COMP213 | `COMP 124 COMP213 DATABASE MANAGEMENT SYSTEM 1 (DBMS1 - kabarak university.docx` |
| P5 | 14/04/2022 (Sem 1, 2022) | COMP124 | `COMP 124 FUNDAMENTALS OF DATABASE MANAGEMENT SYSTEMS - kabarak university.doc` |
| P6 | 26/07/2022 (Sem 2, 2022) | COMP124/COMP121/BBIT121 | `COMP 124 COMP 121 BBIT 121 FUNDAMENTALS OF DATABASE MANAGEMENT SYSTEMS - kabarak university.doc` |
| P7 | 01/08/2022 (Sem 2, 2022) | COMP124/COMP213(TLCM) | `COMP 124 COMP 213(TLCM) DATABASE MANAGEMENT SYSTEM 1 (DBMS1) - kabarak university.docx` |
| P8 | 06/04/2023 (Sem 1, 2023) | COMP124/COMP213/COMP314/INTE121 | `COMP 124COMP213 (TLCM & ACTS)COMP 314 (EDS)INTE121 (BSCSF) DATABASE MANAGEMENT SYSTEM 1 (DBMS1) - kabarak university.docx` |
| P9 | 22/08/2024 (Sem 2, 2024) | COMP124/COMP213/COSF126 | `COMP 124 COMP 213 COSF 126 FUNDAMENTAL OF DATABASE MANAGEMENT SYSTEM - kabarak university.doc` |

**Two exam "families" exist inside this set — know which one is more likely for your sitting:**
- **Family B (dominant, 5/9 papers: P2, P3, P4, P7, P8)** — ER modelling, Suppliers/Parts/Catalog schema, SALESPERSON/ORDERS, normalization via decomposition. This is the safest bet to prepare deeply.
- **Family A (2/9 papers: P5, P6, near-verbatim of each other)** — SQL functions, data abstraction levels, cardinality ratios, Employee-relation SQL, EER bank diagram.
- **P1 (2018)** and **P9 (2024)** are each unique/standalone but share transaction/integrity themes with each other and are the newest evidence of where the paper is heading — do not skip them.

---

## 1. Exam structure

**Identical across all 9 papers, 2018–2024, regardless of code:**
- **Question 1 is compulsory — 30 marks.** Section A.
- **Answer any TWO of Questions 2–5 — 20 marks each.** Section B.
- **Total: 70 marks. Time: 2 hours** (all sittings, whether labelled 9:00–11:00, 11:30–1:30, or 2:00–4:00).
- Instruction wording is stable: *"Answer Question 1 and any other two questions in the answer booklet provided."*

This has not changed in 6 years — treat it as fixed. Practice under exactly these conditions: 1 compulsory + 2 chosen, 2 hours, no calculator needed (all "calculations" are SQL/decomposition, not arithmetic).

Section A (Q1) is always a grab-bag of short, must-know definitions and one SQL/table scenario. Sections B questions (Q2–Q5) each mix one ER-diagram question with one SQL-schema question — pick your two based on which schema/scenario you've drilled hardest.

---

## 2–3. Topic frequency & archetype ranking

Ranking is out of **9 papers** (not 6 — the folder yielded 9 unique sittings after removing the P3 duplicate). Bands re-scaled accordingly:
- **GUARANTEED** = appears in 5/9 papers (56%+)
- **HIGH-FREQUENCY** = appears in 4/9 papers (44%)
- **OCCASIONAL** = appears in 1–2/9 papers

### GUARANTEED (5/9 papers — treat as certain marks)

| # | Archetype | Papers | Verbatim? |
|---|---|---|---|
| G1 | **Suppliers/Parts/Catalog schema** — Chen ERD + SQL (filter by colour, join for cost-by-supplier, suppliers-of-a-part, delete/insert/count/ALTER PK) | P2, P3, P4, P7, P8 | Schema identical every time (`Suppliers(sid,sname,address)`, `Parts(pid,pname,color)`, `Catalog(sid,pid,cost)`); only the colour/supplier-name/part-name plugged in changes |
| G2 | **"A college runs many classes..." ERD** (teacher↔class↔room scenario, cardinality M:N then M:1) | P2, P3, P4, P7, P8 | Scenario text is word-for-word identical; only the required notation changes (UML / crow's-foot / crow-feet) |
| G3 | **Properties of a normalized relation** (list & explain) | P3, P4, P7, P8, P9(loosely) | Same question, marks vary 2–4 |
| G4 | **Composite / derived / multi-valued attribute** definitions with diagrams | P2, P3, P4, P7, P8 | Same three terms every time, sometimes + "key attribute" |

### HIGH-FREQUENCY (4/9 papers)

| # | Archetype | Papers |
|---|---|---|
| H1 | **"A hospital patient has a patient history..." ERD** (1:N, UML notation) | P2, P3, P4, P7 |
| H2 | **SALESPERSON(Name,Age,PercentOfQuota,Salary) / ORDERS(...)** SQL set | P2, P4, P7, P8 |
| H3 | **CIS 200/220/450/480 course table** — repeating groups → 2NF decomposition | P2, P4, P7, P8 |
| H4 | **DFD notations** (Process / Entity / Data flow / Data store) | P2, P4, P7, P8 |
| H5 | **Unary relationship in ER modelling** | P2, P4, P7, P8 |
| H6 | **Three types of functional dependency** (full, partial, transitive) | P2, P4, P7, P8 |
| H7 | **Integrity Constraints** (types + examples) | P2, P3, P4, P7 |
| H8 | **Employee-style DDL/DML bundle** — CREATE, RENAME/ALTER column, DROP table | P5, P6, P7, P8 |

### OCCASIONAL (1–2/9 papers) — but some are 100% verbatim within their family, so still worth a quick pass

| # | Archetype | Papers | Note |
|---|---|---|---|
| O1 | Data abstraction (3 levels) + cardinality ratios M:N/M:1/1:N | P5, P6 | Verbatim between the two |
| O2 | GROUP BY vs ORDER BY / ROUND() vs TRUNC() | P5, P6 | Verbatim |
| O3 | Nested SQL queries on Supplier/Parts/Supply(id,pno,cost) | P5, P6 | Verbatim, constants "Kamau"/"Nuts"/"Mache Hardware" reused |
| O4 | Books/Authors SQL (ISBN, publisher, multi-author) | P5, P6 | Verbatim |
| O5 | Bank EER diagram (checking/savings/loan subclasses) | P5, P6 | Verbatim, "ER" vs "EER" wording only diff |
| O6 | Full worked 1NF→2NF→3NF normalization on a *given* table with real data | P1, P9 | Different data each time but same skeleton — **highest-value practical to master, see §4** |
| O7 | e-voting system context diagram + DFD notation battery | P7, P8 | |
| O8 | Transaction concepts (COMMIT, ROLLBACK, Isolation, Serializability, lock) | P1, P9 | Emerging/recurring theme in the two most different papers — don't ignore |
| O9 | Threats to database / database protection methods | P9 only | Newest paper — could signal a growing topic |
| O10 | Object-oriented data modelling vs relational (benefits/weaknesses) | P9 only | |
| O11 | Three-tier / client-server database architecture | P9 only | |
| O12 | Library BOOK/PUBLISHER SQL + Module relation SQL | P3 only | |

---

## 4. Fully worked calculation/practical archetypes

### G1 — Suppliers / Parts / Catalog (GUARANTEED, appears 5/9 papers)

Schema (identical every sitting):
```sql
Suppliers (sid: integer, sname: varchar, address: string)
Parts     (pid: integer, pname: varchar, color: varchar)
Catalog   (sid: integer, pid: integer, cost: real)
```

**Chen ERD (model answer):** Three rectangles — `SUPPLIERS`, `PARTS`, and a relationship diamond `SUPPLIES` connecting them (Catalog *is* the relationship, carrying `cost` as a relationship attribute). Cardinality: Suppliers **M — N** Parts (a supplier supplies many parts, a part is supplied by many suppliers) — this is why `Catalog` exists as an associative table holding the pair `(sid, pid)` plus `cost`.

**SQL — master template** (values below are what actually appeared across P2/P3/P4/P7/P8; swap the literal for whatever the live paper gives you):

```sql
-- Show all parts of a given colour (seen: red, blue, Blue)
SELECT * FROM Parts WHERE color = 'Blue';

-- Parts + cost supplied by a named supplier (seen: James, Peter, Mache Hardware)
SELECT Parts.pname, Catalog.cost
FROM Parts
JOIN Catalog ON Parts.pid = Catalog.pid
JOIN Suppliers ON Catalog.sid = Suppliers.sid
WHERE Suppliers.sname = 'James';

-- Suppliers who supplied a named part (seen: Nails, Hammer, Bolt)
SELECT Suppliers.sname
FROM Suppliers
JOIN Catalog ON Suppliers.sid = Catalog.sid
JOIN Parts ON Catalog.pid = Parts.pid
WHERE Parts.pname = 'Nails';

-- Delete/remove a part by id (seen: 1020, 2020)
DELETE FROM Parts WHERE pid = 1020;

-- Record details of two new suppliers
INSERT INTO Suppliers (sid, sname, address) VALUES (101, 'ABC Traders', 'Nairobi');
INSERT INTO Suppliers (sid, sname, address) VALUES (102, 'XYZ Ltd', 'Mombasa');

-- Total number of parts available
SELECT COUNT(*) FROM Parts;

-- Set the primary key on Parts using ALTER (a recurring "gotcha" — many students forget ALTER syntax)
ALTER TABLE Parts ADD PRIMARY KEY (pid);
```

**Paper error to flag:** none of the sittings ever give you `Parts.pid` as `PRIMARY KEY` in the initial `CREATE`, yet Q4/Q5 in several papers then asks you to *"set the primary key using ALTER"* — this is deliberate (testing `ALTER TABLE ... ADD PRIMARY KEY`), not a typo. Don't "fix" it by assuming the key was already set; that loses you the mark for the ALTER statement itself.

---

### H3 — CIS course table → 2NF/3NF decomposition (HIGH-FREQUENCY, 4/9 papers)

Table given (identical data every time it appears):

| CourseNo | CourseName | StudentName | Address | Credits |
|---|---|---|---|---|
| CIS 200 | Information Systems | John Warner | 23 Main Street | 5 |
| CIS 220 | Information Systems | Tim Hoffman | 87 River Road | 5 |
| CIS 220 | Information Systems | Jenny Lin | 185 Winder Circle | 5 |
| CIS 450 | Systems Analysis and Design | Alice Chalmers | 5483 Ocean Boulevard | 5 |
| CIS 480 | Communication Networks | John Warner | 23 Main Street | 5 |
| CIS 480 | Communication Networks | Jenny Lin | 185 Winder Circle | 5 |

**Step 1 — identify the key.** No single column is unique (CourseNo repeats, StudentName repeats). The candidate key is the composite **(CourseNo, StudentName)**.

**Step 2 — is it in 1NF?** Yes — every cell holds a single atomic value, no repeating groups within a row. ✅ 1NF.

**Step 3 — is it in 2NF?** Check every non-key attribute for *partial* dependency on only part of the composite key:
- `CourseName` depends only on `CourseNo` → **partial dependency** ❌
- `Credits` depends only on `CourseNo` → **partial dependency** ❌
- `Address` depends only on `StudentName` → **partial dependency** ❌

All three non-key attributes fail → **not in 2NF.**

**Step 4 — decompose into 2NF/3NF:**
```
COURSE(CourseNo PK, CourseName, Credits)
STUDENT(StudentName PK, Address)
ENROLLS(CourseNo FK, StudentName FK)   -- composite PK, junction table for the M:N
```
Check for transitive dependency inside `COURSE`: none — `Credits` and `CourseName` both depend directly (and only) on `CourseNo`. So this decomposition is already in **3NF**.

**Flag for method marks:** the paper uses `StudentName` as a key in `STUDENT`, which is bad database design in the real world (names are not guaranteed unique — two "John Warner"s would collide). If you have space, write one line: *"Assumption: StudentName is treated as unique for this exercise; in practice a surrogate StudentID would be used."* Examiners give this an implicit nod and it protects you if two students genuinely share a name in a different paper's data.

---

### O6 — Full worked 1NF→2NF→3NF normalization (P1 & P9 — two independent worked examples, master the *method*, not the specific tables)

**P1 (2018) — Staffs table:**

| StaffNo | Fname | Position | Salary | BranchNo | Branchaddress |
|---|---|---|---|---|---|
| S002 | Kay | Manager | 50000 | B003 | Nairobi |
| S005 | Hassan | Ass. Manager | 30000 | B004 | Mombasa |
| S007 | Jane | HR | 45000 | B002 | Nakuru |
| S005 | Hassan | Ass. Manager | 30000 | B004 | Mombasa |

**⚠️ Error in the paper:** row 4 is an exact duplicate of row 2 (same StaffNo, same everything). This is either a copy-paste typo in the original paper or a deliberate trap to see if you notice redundancy. **How to handle it:** state explicitly in your answer, *"Row 4 duplicates Row 2 — treated as a single tuple; duplication itself further motivates normalization."* This earns you the observation mark without losing time trying to reconcile a genuine third staff record that doesn't exist.

PK given by the paper = **(BranchNo, StaffNo)** composite.

- 1NF: ✅ already atomic, tabular, as given.
- 2NF check: `Fname`, `Position`, `Salary` depend only on `StaffNo` (partial); `Branchaddress` depends only on `BranchNo` (partial) → **not 2NF**.
- Decompose:
```
STAFF(StaffNo PK, Fname, Position, Salary, BranchNo FK)
BRANCH(BranchNo PK, Branchaddress)
```
- 3NF check on `STAFF`: no evidence any non-key attribute (Fname/Position/Salary) determines another non-key attribute → already **3NF**.

**P9 (2024) — same skeleton question ("why is this table not in 2NF... normalize to 3NF... identify PK/AK/FK"), but the table itself is embedded as an image in the original .docx and did not survive text extraction.** You must open the original file directly to see the actual data — see §6 below. The *method* is identical to the two worked examples above: find the key → check partial dependency → split off the attributes that depend on only part of the key → re-check for transitive dependency → done.

---

## 5. Model theory answers by mark depth

### "State/explain properties of a normalized relation" (G3 — appears at 2, 3, and 4 marks across papers)

**2-mark version** (P7): *"A normalized relation is one where every attribute holds a single atomic value and there is no repeating group. One property: each row is uniquely identifiable by a primary key."*

**4-mark version** (P3, P4, P8 — "three/four properties"):
1. Every column contains atomic (indivisible) values — no multi-valued or composite fields.
2. Each row is unique, identified by a primary key.
3. All non-key attributes are fully functionally dependent on the whole primary key (no partial dependency).
4. There is no transitive dependency between non-key attributes.

Depth rule: at 2 marks, *define + name one property*. At 4+ marks, *name and briefly justify each property* — one clause of "why it matters" per property, not just a list.

---

### "Explain Integrity Constraints" (H7 — ranges 2 to 6 marks)

**2-mark version:** *"Integrity constraints are rules enforced on a database to ensure the accuracy and consistency of data, e.g. that a primary key value cannot be null."*

**6-mark version (explain three types, P6-style "6 marks"):**
1. **Entity integrity** — every table must have a primary key, and no part of that key may be NULL, so every row is uniquely and unambiguously identifiable. *Example: an EMPLOYEE table cannot have a row with a blank EmpID.*
2. **Referential integrity** — a foreign key value must either match an existing primary key value in the referenced table, or be NULL. *Example: an ORDER's SalespersonID must exist in the SALESPERSON table.*
3. **Domain integrity** — values in a column must fall within the defined data type/range for that attribute. *Example: `Age` cannot be negative or store text.*

At 2 marks give one definition + one example. At 4–6 marks, name and exemplify two or three types — one full sentence of explanation plus a concrete example per type.

---

### "Distinguish cardinality and existence in ER-modelling" (appears at 2 and 4 marks)

**2-mark version:** *"Cardinality states the maximum number of instances one entity can be associated with in another (e.g. 1:1, 1:N, M:N). Existence states whether the relationship is mandatory or optional for an entity instance."*

**4-mark version:** add worked contrast: *"E.g. in a STUDENT–COURSE relationship, cardinality of M:N means a student can register for many courses and a course can have many students. Existence asks: must every student be registered for at least one course (mandatory), or can a student exist in the database before registering (optional)? Cardinality answers 'how many', existence answers 'must it happen at all'."*

---

### "Three types of functional dependency" (H6 — consistently 3 marks, list only)

1. **Full functional dependency** — a non-key attribute depends on the *entire* composite key, not just part of it.
2. **Partial functional dependency** — a non-key attribute depends on only *part* of a composite key (this is what 2NF removes).
3. **Transitive functional dependency** — a non-key attribute depends on another non-key attribute rather than directly on the key (this is what 3NF removes).

At 3 marks, one line each is sufficient — do not over-write this one, it's a quick list-and-define question.

---

### "Explain Unary relationship in ER modelling" (H5 — 2–3 marks)

**Model answer:** *"A unary (recursive/self-referencing) relationship is one where an entity relates to another instance of the same entity type, rather than to a different entity."* **Example:** an EMPLOYEE entity where one employee (a manager) *supervises* other employees — both ends of the relationship are the EMPLOYEE entity. Draw a single rectangle labelled EMPLOYEE with a relationship diamond looping back onto itself, labelled "supervises", with cardinality 1:N (one manager supervises many employees).

---

## 6. Questions dependent on figures/diagrams — practice from the ORIGINAL files, not this guide

Word's plain-text export strips embedded images and some tables. The following questions reference a diagram/table that **did not survive conversion** — you must open the original `.docx`/`.doc` in `COMP_124/` to see it:

| Paper | Question | What's missing |
|---|---|---|
| P4 (COMP213, 2021) | Q1c | Entity-relationship diagram to interpret |
| P4 (COMP213, 2021) | Q1e | Fragment of an ER diagram (Match/Player schema) to complete as SQL |
| P7 (COMP213-TLCM, 2022) | Q1a | Alice's DVD-lending E-R diagram (the whole compulsory Q1 hinges on reading this diagram correctly) |
| P9 (COMP213/COSF126, 2024) | Q5b | The table to be normalized to 3NF is embedded as an image — the "why not 2NF" question is unanswerable without it |

For every other diagram-drawing question in this guide (college-classes ERD, hospital-patient ERD, Chen ERD for Suppliers/Parts/Catalog, DFD notations, bank EER diagram, e-voting context diagram) — **you are the one drawing the diagram**, so no source figure is needed; just make sure you've practised drawing each notation (Chen, crow's-foot, UML, DFD) by hand from the scenario text, since notation style is what the marker checks first.

**Action item:** before your exam, physically open P4, P7, and P9 in Word and study those three diagrams — they cannot be reconstructed from text.

---

## 7. Week-by-week study sequence

Assuming ~8–9 weeks before mid-October 2026 sitting. Foundations first, then dependent topics, finishing with full timed papers.

**Week 1 — Foundations & definitions (Section A material)**
- Data models, DBMS features, 3 levels of data abstraction (External/Conceptual/Internal), file-based vs database approach, program-data (in)dependence.
- Terms: entity, attribute, tuple, relation, primary/foreign/candidate/alternate key.
- Memorize the exam structure (§1) and do one untimed pass through Q1 of any two papers just to get used to the density.

**Week 2 — ER modelling vocabulary + notations**
- Composite, derived, multi-valued attributes (G4) — practice drawing all three in Chen, crow's-foot, and UML notation.
- Cardinality vs existence, unary relationships (H5).
- Draw G2 (college classes) and H1 (hospital patient) from memory in all three notations — these two scenarios alone cover 5/9 and 4/9 papers respectively.

**Week 3 — Integrity constraints & functional dependency theory**
- Entity/referential/domain integrity (H7).
- Full/partial/transitive functional dependency (H6) — this is the theory prerequisite for Week 4's normalization, don't skip it.
- Transaction concepts (O8: COMMIT, ROLLBACK, isolation, serializability, locking) — light but recurring.

**Week 4 — Normalization (the practical backbone)**
- Work through both full 1NF→2NF→3NF examples in §4 (P1 Staffs table, and re-derive P9's method once you've viewed the original diagram).
- Then do the CIS course-table decomposition (H3) from memory, timed to 10 minutes.
- By end of week, you should be able to take *any* unseen table and correctly identify NF violations and decompose in under 8 minutes.

**Week 5 — SQL: DDL/DML fluency**
- CREATE/RENAME/ALTER/DROP TABLE (H8 Employee-style bundle).
- INSERT, DELETE, UPDATE, basic SELECT with WHERE, BETWEEN, ORDER BY.
- Views (CREATE VIEW) — O1's "5 merits of views" theory pairs with this.

**Week 6 — SQL: joins, aggregates, nested queries**
- Master G1 (Suppliers/Parts/Catalog) cold — all 7 SQL variants in §4, with placeholder-swapping practice (different colour/supplier/part names).
- JOIN types (RIGHT/LEFT — Family A specific but cheap marks if your paper turns out to be that family).
- Aggregate functions (COUNT, AVG), GROUP BY vs ORDER BY, single-row vs multi-row functions.
- Nested/subqueries (O3 Supplier/Parts/Supply mini-schema).

**Week 7 — Architecture & the "newer" 2024-style topics**
- Three-schema architecture, client-server, three-tier architecture (O11).
- Object-oriented data modelling vs relational (O10).
- Threats to databases & protection methods (O9).
- DFD notations + e-voting context diagram (H4/O7).
- These are lower-frequency historically but are exactly what showed up in the *newest* paper (P9, 2024) — since your sitting is even later, weight this week seriously.

**Week 8 — Consolidation + first timed paper**
- Re-draw G1, G2, G4, H1 diagrams from memory, no notes, timed 15 min total.
- Sit **P8 (2023)** as a full timed paper (2 hours, Q1 + any 2) — it's the most recent Family-B paper and the best single dress rehearsal.
- Mark yourself against §4/§5 model answers; identify weak archetypes.

**Week 9 — Timed past papers + gap-filling**
- Day 1–2: sit **P9 (2024)** timed — this is your best predictor of question style, since it's both newest and least like the others.
- Day 3: sit **P7 (2022)** timed — heaviest-weighted Family-B paper.
- Day 4: sit **P6 (2022)** timed — covers you if the sitting turns out Family A.
- Day 5–6: revisit only the archetypes you missed marks on; redo those SQL/ERD questions from scratch.
- Day 7: light review only — re-read this guide's §4 and §5, do not cram new material two days before the exam.

---

*Guide compiled from all 9 unique COMP 124 past papers found in `COMP_124/` as of 2026-07-14. If a 10th/11th paper surfaces later, check whether it changes the G1–G4/H1–H8 frequency counts before trusting this ranking blindly.*
