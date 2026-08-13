# COMP 124 / COMP 213 / COSF 126 / COSF 213 / INTE 121 / BBIT 121 — Database Management Systems I (Fundamentals of DBMS) — Exam-Focused Revision Guide

Kabarak University · Y1S2 · Compiled from 9 past papers · Retake sitting: mid-October 2026 · Guide date: 04 Aug 2026

---

## 0. Papers used (source list)

| # | Sitting as printed | Release label | Book ID | Unit code(s) on cover | Notes |
|---|---|---|---|---|---|
| **P1** | Third Semester 2020 AY, Sep–Dec session, **10/02/2021**, 11:30–1:30 | Feb 2021 | 3373 | COMP124 / COSF 213 — "DBMS1" | Q-numbering partially lost in extraction (sub-parts appear as bare paragraphs) |
| **P2** | Second Semester 2021 AY, May–Aug session, **16/08/2021**, 9:00–11:00 | Aug 2021 | 5300 | COMP 124 / COMP 213 — "DBMS1" | ~90% the same content as P1, re-ordered into Section A/B; a few numbers/names swapped |
| **P3** | Second Semester 2020/2021 AY, Jan–Apr session, **12/04/2021**, 2:00–4:00 | Apr 2021 | 5544 | COMP 124 / COSF 126 — "DBMS1" | Q3 header printed as "QUESTION" with **no number** |
| **P4** | Second Semester 2018/2019 AY, August 2018, date field blank | Aug 2018 | 5714 | COMP 124 / INTE 121 — "Fundamentals of DBMS" | Oldest paper; different flavour (transactions, security, joins). Tables are ASCII art and survived extraction |
| **P5** | First Semester 2022 AY, Jan–Apr session, **14/04/2022**, 9:00–11:00 | Apr 2022 | 7487 | COMP 124 — "Fundamentals of DBMS" | **Near-identical twin of P8** (see below) |
| **P6** | First Semester 2023 AY, Jan–Apr session, **6/04/2023**, 9:00–11:00 | Apr 2023 | 8152 | COMP 124 / COMP213 / COMP 314 / INTE121 — "DBMS1" | 200 copies, New Meeting Facility Door 4 |
| **P7** | Second Semester 2022 AY, May–Aug session, **1/08/2022**, 11:30–1:30 | Aug 2022 | 9864 | COMP124 / COMP213 — "DBMS1" | Q1 is built round an **E-R diagram image that did not extract** |
| **P8** | Second Semester 2022 AY, May–Aug session, **26/07/2022**, 2:00–4:00 | Aug 2022 | 9875 | COMP 124 / COMP 121 / BBIT 121 — "Fundamentals of DBMS" | **Near-identical twin of P5** |
| **P9** | Second Semester 2024 AY, May–Aug session, **22/08/2024**, 11:30–1:30 | Aug 2024 | 13631 | COMP 124 / COMP 213 / COSF 126 — "Fundamental of DBMS" | Most recent paper. **Four `[pic]` image placeholders** — the ERD, the Match/players fragment, the Employees Details extract and the Q5 normalization table are all missing |

### Duplicate / near-duplicate handling

- **P5 and P8 are near-identical papers** (same Q1–Q5, same Employee relation, same Students table, same Books/Authors code, same bank-accounts scenario). The only differences found in the text are:
  - Q1(b): "**Enlist** any four features" (P5) vs "**Describe** any four features" (P8);
  - Q1(d): commands under "**DCL** and TCL" (P5) vs "**DML** and TCL" (P8);
  - Q4(c)(i): "Draw an **EER** diagram for the bank" (P5) vs "Draw an **ER** diagram for the bank" (P8).
  They are therefore **one paper design sat twice**. In §2 I list both P-numbers but you should read "P5+P8" as *one* distinct design when judging how many independent times a topic was set.
- **P1 and P2 are not duplicates but are ~90% overlapping** (same compulsory question content, same scenarios, same relation schemas; P2 re-labels sections and swaps "Multi-valued attributes"→"Derived attributes", `Courses`→`Units`, `blue`→`red`, `James`→`Peter`, `Nails`→`Hammer`, "Intro to Business"→"Basic Accountancy"). (The SALESPERSON/ORDERS "has an order with Abernathy Construction" wording is *not* swapped between P1 and P2 — both use "Abernathy Construction" identically; the real customer-name variation on that question is across other paper pairs — P6 uses "Kabarak University"/"KCB Bank", P7 uses "ABC Bank" and "Abernathy Construction" — see §4.5.) Both P1/P2 are counted, but note that **the same author clearly recycles this bank of questions with cosmetic edits — that is exactly why the frequency table below is so predictive.**

### Two visible paper "lineages"

There are two distinct exam styles sharing the COMP 124 code. Know which one you are sitting:

| Lineage | Papers | Flavour |
|---|---|---|
| **L-A "DBMS1"** (CS / Telecom / Actuarial / CSF) | P1, P2, P3, P6, P7 | ER modelling (Chen/crow's-foot/UML), file-based vs database approach, normalization of the *CourseNo* table, DFDs, Suppliers/Parts/Catalog + SALESPERSON/ORDERS SQL |
| **L-B "Fundamentals of DBMS"** (IT / BBIT / BMIT, and P9 for CS) | P4, P5, P8, P9 | SQL functions (single/multi-row, ROUND/TRUNC, GROUP BY), views, joins, transactions & ACID, database security, three-tier architecture, normalization from a supplied table |

P9 (the most recent paper, and the one aimed at BCS/BTelecom/BCSecurity) is **L-B style** — so if your retake follows the newest template, weight L-B topics up. But because the unit code is identical and examiners rotate, **prepare both**; §2 pools all 9 papers.

### Extraction quality note
Table cells in P1, P2, P3, P6, P7 flattened to one value per line (so the *Module*, *CourseNo* and *RegNo* tables are readable but un-gridded); automatic list numbering was lost in those five papers, so sub-part letters below are inferred from order and mark values. P4's tables are ASCII and intact. P5/P8/P9 use `[pic]` placeholders for images — **all image content is genuinely lost** (see §6).

---

## 1. Exam structure

Stable across all nine papers, 2018 → 2024:

- **Time: 2 hours.** P4 states "TIME: 2 HRS"; the others give a clock window — 9:00–11:00 (P2, P5, P6), 11:30–1:30 (P1, P7, P9), 2:00–4:00 (P3, P8). All are 2-hour slots. *Check your own retake timetable — the slot varies by sitting.*
- **Five questions, Q1–Q5.**
- **Section A — Question 1, compulsory, 30 marks.** Broken into many small lettered/roman sub-parts (typically 8–15 items worth 1–8 marks each). Always a mixed bag: 2–3 definitions, one ER/notation drawing item, one normalization or properties item, and a block of 4–6 short SQL statements.
- **Section B — answer ANY TWO of Q2, Q3, Q4, Q5, each 20 marks.**
- **Stated total: 70 marks** (Section A = 30, Section B = 40). P2, P5, P6, P7, P8, P9 print these section totals explicitly; P1, P3, P4 print only the per-question marks, which sum identically (30 + 20 + 20). No paper claims 100 marks. Do **not** budget as if there were 100 marks — the mark-to-minute ratio is ~1.7 min/mark, which is generous, so write full SQL and label diagrams properly.
- **Standard instruction block** (P2, P5, P6, P7, P8, P9): answer in the booklet, don't write on the question paper, clearly indicate the question number, write legibly. P4 adds "Show your working clearly".
- **No formula sheet / no constants** — this is a written+SQL paper. Nothing is provided; everything (SQL syntax, ER notations, normal-form rules) must be memorised.

### Observed drift over time
- 2018 (P4) and 2022 (P5/P8) L-B papers put heavy weight on **transactions, security, views, functions and joins**.
- 2021–2023 L-A papers (P1, P2, P3, P6, P7) put heavy weight on **ER diagram drawing + normalization + DDL/DML**.
- 2024 (P9) merges the two: ER interpretation + SQL DDL/DML in Section A, then OO modelling / three-tier architecture / security in Q2, SQL in Q3, four ER diagrams in Q4, and full 1NF→3NF normalization in Q5.

### Practical implication
Section A is compulsory and is composed almost entirely of the recurring short items in §2. Because Section B always offers **four** 20-mark questions and you need only **two**, you can afford to be weak in exactly one big area — but every Section B question in every paper contains **either SQL or an ER diagram or a normalization decomposition**, usually two of the three. Those three skills are non-optional.

---

## 2. Topic frequency analysis (9 papers; remember P5≈P8)

★ = appears with essentially identical wording/data (verbatim recycling).

| # | Archetype | Papers | Freq | Band |
|---|---|---|---|---|
| 1 | **Basic SELECT/WHERE/BETWEEN/ORDER BY/COUNT/UPDATE/DELETE/INSERT** on a supplied relation | P1,P2,P3,P4,P5,P6,P7,P8,P9 | 9/9 | **Guaranteed** |
| 2 | **SQL DDL: CREATE DATABASE, CREATE TABLE, ALTER (add/rename column, add PK/FK), DROP TABLE** | P3,P4,P5,P6,P7,P8,P9 | 7/9 | **Guaranteed** |
| 3 | **Suppliers / Parts / Catalog schema** — Chen ERD + SQL (blue/red parts, cost by supplier, suppliers of Nails/Hammer/Bolt, part id 1020/2020, COUNT parts, DELETE all, insert 2 suppliers, ALTER set PK, rename pname) ★ | P1,P2,P3,P6,P7 (+ nested-query variant `Supplier/Parts/Supply` in P5,P8) | 5/9 (7/9 incl. variant) | **Guaranteed** |
| 4 | **ER attribute types drawn/defined: composite, multi-valued, derived (± key)** ★ | P1,P2,P3,P4,P6,P7 | 6/9 | **Guaranteed** |
| 5 | **Normalized relation: definition + properties (2–4 of them)** ★ | P1,P2,P3,P4,P6,P7 | 6/9 | **Guaranteed** |
| 6 | **Cardinality / existence (± degree, optionality)** | P1,P2,P3,P4,P7,P9 | 6/9 | **Guaranteed** |
| 7 | **Integrity constraints — explain any TWO types** (P9 asks entity vs referential specifically) | P1,P2,P3,P6,P7,P9 | 6/9 | **Guaranteed** |
| 8 | **Three-level architecture / three levels of data abstraction / DBMS architecture diagram** (P9: "three tier") | P1,P2,P4,P5,P8,P9 | 6/9 | **Guaranteed** |
| 9 | **`CourseNo, CourseName, StudentName, Address, Credits` table — "what normal form? decompose to remove redundancy"** ★ *(identical 6 rows every time)* | P1,P2,P3,P6,P7 | 5/9 | **Guaranteed** |
| 10 | **Hospital patient / patient-history ERD (UML notation, 3 example attributes)** ★ | P1,P2,P3,P7,P9 | 5/9 | **Guaranteed** |
| 11 | **SALESPERSON + ORDERS schema SQL** (create both, who has an order with X, who does NOT, ORDER BY salary ASC, change salary) ★ | P1,P2,P6,P7 | 4/9 | High-frequency |
| 12 | **University / departments / courses / modules / lecturers ERD (crow's-foot)** ★ (P9 sets a lecturer–module–lecture–student variant) | P1,P2,P3,P7 (+P9 variant) | 4/9 (5/9) | High-frequency |
| 13 | **College classes / teachers / rooms ERD** ★ (UML in P1,P2; crow's-feet in P6,P7) | P1,P2,P6,P7 | 4/9 | High-frequency |
| 14 | **Unary (recursive) relationship — describe + example diagram** | P1,P2,P6,P7 | 4/9 | High-frequency |
| 15 | **Three types of functional dependency** | P1,P2,P6,P7 | 4/9 | High-frequency |
| 16 | **Problems of data redundancy addressed by normalization (insert/update/delete anomalies)** | P1,P2,P6,P7 | 4/9 | High-frequency |
| 17 | **DFD notations (process, entity, data flow, data store) + context diagram of the Kabarak e-voting system** | P1,P2,P6,P7 | 4/9 | High-frequency |
| 18 | **File-based approach: diagram, two limitations, program–data dependence (vs independence)** | P1,P2,P3 | 3/9 | High-frequency |
| 19 | **`Module (ModuleName, Level, CourseCode, StaffNo)` SQL** — create db, INSERT, LIKE '%S', COUNT GROUP BY Level, DELETE a module ★ | P1,P2,P3 | 3/9 | High-frequency |
| 20 | **Logical vs physical data independence** | P1,P2,P4 | 3/9 | High-frequency |
| 21 | **Conceptual (and logical) database design phase** | P3,P4,P6 | 3/9 | High-frequency |
| 22 | **Views — CREATE VIEW and/or merits of views over tables** | P4,P5,P8 | 3/9 | High-frequency |
| 23 | **Primary key vs foreign key / "what does PK mean"** | P4,P5,P8 (+P9 entity vs referential) | 3/9 | High-frequency |
| 24 | **Joins — natural join, LEFT vs RIGHT JOIN** | P4,P5,P8 | 3/9 | High-frequency |
| 25 | **Features/characteristics of the DBMS (database) approach** | P4,P5,P8 | 3/9 | High-frequency |
| 26 | **Stepwise 1NF → 2NF → 3NF on a *different* supplied table** (P4 Staffs; P6 RegNo/Courses/Grades; P9 image table) | P4,P6,P9 | 3/9 | High-frequency |
| 27 | Single-row vs multiple-row functions; LENGTH(); AVG(); GROUP BY vs ORDER BY; ROUND() vs TRUNC() | P5,P8 | 2/9 | Occasional |
| 28 | Employee relation ★ (Empl001 Tulizo Mariam 45,660 …): ALTER add Full_name + Current_Salary, CONCAT, **5% increment update** | P5,P8 | 2/9 | Occasional |
| 29 | Students table ★ (S001–S004 fee balances): AVG, ">12000 AND name contains 'a'", CREATE VIEW `Student_feebal_view` | P5,P8 | 2/9 | Occasional |
| 30 | Define Data Model / Relation / Attribute / Tuple | P5,P8 | 2/9 | Occasional |
| 31 | Cardinality ratios M:N, M:1, 1:N with examples | P5,P8 | 2/9 | Occasional |
| 32 | Bank checking/savings/loan → EER diagram + schema diagram | P5,P8 | 2/9 | Occasional |
| 33 | `users` table DDL (auto-increment id, username, SHA password, reg_date) | P5,P8 | 2/9 | Occasional |
| 34 | Books/Authors SQL (ADD publisher; non-'fiction' idns; isbns with >1 author; count books per author) | P5,P8 | 2/9 | Occasional |
| 35 | Three schema objects in MySQL | P5,P8 | 2/9 | Occasional |
| 36 | Transactions: ACID properties; define transaction/isolation/commit/serializability/lock; COMMIT vs ROLLBACK | P4,P9 | 2/9 | Occasional |
| 37 | Database security: threats & impacts, computer-based controls, five protection methods | P4,P9 | 2/9 | Occasional |
| 38 | `DISTINCT` behaviour (what does the query do / draw result / A vs B) | P4,P9 | 2/9 | Occasional |
| 39 | Types of information systems (two); business information produced by application programs | P1,P2 | 2/9 | Occasional |
| 40 | **Interpret / label a *supplied* ER diagram** (P7 Alice DVDs: name E1,K1,A1,A2,E2,K2,A5,A6, name the notation, write relation schemas; P9: interpret ERD, translate "Match" to SQL, explain `season_score`) | P7,P9 | 2/9 | Occasional — **figure-dependent** |
| 41 | DELETE vs TRUNCATE | P4 | 1/9 | Rare |
| 42 | Five commonly used SQL constraints | P4 | 1/9 | Rare |
| 43 | Persons/Items INSERT + natural join + define foreign key | P4 | 1/9 | Rare |
| 44 | Physical vs logical database designers | P4 | 1/9 | Rare |
| 45 | Library BOOK/PUBLISHER schema with FK (create db, create relations, books by McGrawLL, ALTER to set FK) | P3 | 1/9 | Rare |
| 46 | Participant / degree of a relationship / entity instance / attribute | P3 | 1/9 | Rare |
| 47 | Researchers–universities–articles ERD (Chen) | P3 | 1/9 | Rare |
| 48 | Relation schema / candidate key / alternate key | P6 | 1/9 | Rare |
| 49 | Describe the relational data model with an example diagram | P6 | 1/9 | Rare |
| 50 | Object-oriented data modelling: 3 benefits + 3 weaknesses vs relational | P9 | 1/9 | Rare |
| 51 | Two circumstances for adopting client–server database architecture | P9 | 1/9 | Rare |
| 52 | Strong vs weak entity | P9 | 1/9 | Rare |
| 53 | Characteristics of a table violating 1NF + how to convert to 1NF | P9 | 1/9 | Rare (but overlaps #26) |

---

## 3. Ranked archetypes — study priority order

### GUARANTEED (5–9 of 9) — must be reflex
1. **Basic SQL DML** — SELECT/WHERE/AND/BETWEEN/LIKE/ORDER BY/COUNT/GROUP BY, INSERT, UPDATE, DELETE (9/9).
2. **SQL DDL** — CREATE DATABASE / CREATE TABLE with datatypes + PK + FK, ALTER (ADD column, RENAME column, ADD PRIMARY KEY), DROP TABLE (7/9).
3. **Suppliers / Parts / Catalog** — memorise the ERD *and* all eight recurring queries (5–7 of 9).
4. **ER attribute notations** — composite, multi-valued, derived, key, in Chen notation (6/9).
5. **Normalized relation — definition + properties** (6/9).
6. **Cardinality, existence, degree, optionality** (6/9).
7. **Integrity constraints — two types, mechanism** (6/9).
8. **ANSI-SPARC three-level architecture + data independence** (6/9, and it is 5–6 marks each time).
9. **The `CourseNo … Credits` table — 1NF → decompose** (5/9, ★ identical data).
10. **Hospital patient/history ERD in UML** (5/9, ★ identical wording).

### HIGH-FREQUENCY (3–4 of 9)
11. SALESPERSON + ORDERS SQL (including the NOT-IN / anti-join query).
12. University–department–course–module–lecturer ERD (crow's-foot).
13. College–classes–teachers–rooms ERD.
14. Unary/recursive relationship + example.
15. Three types of functional dependency.
16. Data-redundancy anomalies (insert, update, deletion, +inconsistency).
17. DFD symbols + Kabarak e-voting context diagram.
18. File-based approach: diagram, limitations, program–data dependence.
19. `Module` relation SQL (LIKE '%S', COUNT…GROUP BY Level).
20. Logical vs physical data independence.
21. Conceptual / logical design phases.
22. Views: creation + five merits.
23. PK vs FK.
24. Joins: natural, LEFT, RIGHT.
25. Features/characteristics of the database approach.
26. Stepwise 1NF→2NF→3NF on an unfamiliar table (this is the *transferable* version of #9 — P9 set it as a 20-mark question).

### OCCASIONAL (2 of 9) — cheap if you've seen them once
27. Single-row vs multi-row functions, LENGTH, AVG, GROUP BY vs ORDER BY, ROUND vs TRUNC.
28. Employee 5% salary-increment update + CONCAT.
29. Students fee-balance table (AVG, LIKE, VIEW).
30. Data model / relation / attribute / tuple definitions.
31. Cardinality ratios M:N, M:1, 1:N.
32. Bank accounts EER + schema diagram (specialisation/generalisation).
33. `users` table DDL with SHA-format password.
34. Books/Authors queries (GROUP BY … HAVING).
35. MySQL schema objects.
36. Transactions & ACID; COMMIT vs ROLLBACK.
37. Database security: threats, impacts, controls.
38. DISTINCT.
39. Types of information systems / business information.
40. Interpreting a supplied ER diagram (figure-dependent).

### RARE (1 of 9) — read once, don't drill
41–53: DELETE vs TRUNCATE, five SQL constraints, Persons/Items natural join, physical vs logical designers, Library FK SQL, participant/degree/entity-instance, candidate & alternate key, relational data model, OO modelling pros/cons, client–server circumstances, strong vs weak entity, 1NF violation characteristics.

---

## 4. Worked solutions — every recurring "calculation" archetype

This unit's calculations are **SQL statements, normal-form decompositions, and a handful of arithmetic/result-set items**. All values below are the ones actually printed on the papers. Dialect note: I give ANSI/MySQL-flavoured SQL and flag where Oracle differs — either is accepted, but **be consistent within one answer**.

---

### 4.1 The `CourseNo` table — normal form + decomposition ★ GUARANTEED (5/9)

**As printed (identical in P1, P2, P3, P6, P7):**

| CourseNo | CourseName | StudentName | Address | Credits |
|---|---|---|---|---|
| CIS 200 | Information Systems | John Warner | 23 Main Street | 5 |
| CIS 220 | Information Systems | Tim Hoffman | 87 River Road | 5 |
| CIS 220 | Information Systems | Jenny Lin | 185 Winder Circle | 5 |
| CIS 450 | Systems Analysis and Design | Alice Chalmers | 5483 Ocean Boulevard | 5 |
| CIS 480 | Communication Networks | John Warner | 23 Main Street | 5 |
| CIS 480 | Communication Networks | Jenny Lin | 185 Winder Circle | 5 |

Marks asked: "repeating groups? redundant vs non-redundant duplication" (2–3), "what normal form? explain" (2–3), "convert to 2NF / decompose to eliminate redundancy" (4–6).

**Step 1 — repeating groups / 1NF check.**
Every cell holds a single atomic value; there is **no repeating group and no multi-valued attribute**. Therefore the relation **is in 1NF**.

**Step 2 — redundant vs non-redundant duplication.**
- **Non-redundant duplication** = repetition that is *necessary* to keep tuples distinct / to record genuinely different facts. `CIS 220` appearing twice is non-redundant: the two rows record two *different* enrolments (Tim Hoffman, Jenny Lin). Likewise `CIS 480` twice.
- **Redundant duplication** = the same fact stored more than once, with no need. `John Warner → 23 Main Street` is stored twice (rows 1 and 5); `Jenny Lin → 185 Winder Circle` twice (rows 3 and 6); `CIS 220 → Information Systems, 5 credits` twice; `CIS 480 → Communication Networks, 5` twice. These are the redundancies normalization must remove.

**Step 3 — identify the key and the FDs.**
No single attribute is unique. The only determinant of a whole row is the pair:
```
Primary key = {CourseNo, StudentName}
```
Functional dependencies:
```
CourseNo               → CourseName, Credits      (partial dependency — LHS is part of the PK)
StudentName            → Address                  (partial dependency)
{CourseNo, StudentName} → (nothing else)
```
**Step 4 — state the normal form.**
The relation is **in 1NF only, and not in 2NF**, because non-key attributes (CourseName, Credits, Address) depend on only *part* of the composite primary key rather than on the whole of it.

**Step 5 — decompose (2NF, which is also already 3NF here).**
```
COURSE   (CourseNo PK, CourseName, Credits)
STUDENT  (StudentName PK, Address)
ENROLMENT(CourseNo FK → COURSE, StudentName FK → STUDENT)   PK = {CourseNo, StudentName}
```
Populated:
```
COURSE:    CIS 200 | Information Systems         | 5
           CIS 220 | Information Systems         | 5
           CIS 450 | Systems Analysis and Design | 5
           CIS 480 | Communication Networks      | 5

STUDENT:   John Warner    | 23 Main Street
           Tim Hoffman    | 87 River Road
           Jenny Lin      | 185 Winder Circle
           Alice Chalmers | 5483 Ocean Boulevard

ENROLMENT: (CIS 200, John Warner) (CIS 220, Tim Hoffman) (CIS 220, Jenny Lin)
           (CIS 450, Alice Chalmers) (CIS 480, John Warner) (CIS 480, Jenny Lin)
```
**Rules to quote for the "explain the rules followed" marks:** (i) a relation is in 2NF if it is in 1NF **and** every non-key attribute is *fully* functionally dependent on the whole primary key; (ii) to achieve this, remove each partially-dependent attribute set into a new relation whose key is the part of the composite key it actually depends on, and (iii) leave the original key attributes behind as a linking relation with foreign keys.

**3NF check (for the "decompose to eliminate redundancy, 6 marks" wording):** in each new relation there is a single-attribute key and no non-key attribute determines another non-key attribute, so there are no transitive dependencies — **all three relations are already in 3NF.** Say so explicitly; it earns the last mark.

> ⚠ **Two data quirks worth one sentence each (examiner-pleasing):** (a) `CIS 200` and `CIS 220` both carry CourseName "Information Systems" — that is legal (CourseName is not a key) but shows CourseNo → CourseName is the right direction, not the reverse. (b) `Credits` is 5 in every row, so it is *constant* in this instance; in the general schema it is still dependent on CourseNo, so it belongs in COURSE. (c) Using `StudentName` as a key is bad practice (names are not unique) — mention that a surrogate `StudentNo` would be introduced in a real design.

---

### 4.2 P4's `Staffs` table — 1NF / 2NF / 3NF ★ (P4 Q2d, 3+3+3 marks)

**As printed:**

| StaffNo | Fname | Position | Salary | BranchNo | Branchaddress |
|---|---|---|---|---|---|
| S002 | Kay | Manager | 50000 | B003 | Nairobi |
| S005 | Hassan | Ass. Manager | 30000 | B004 | Mombasa |
| S007 | Jane | HR | 45000 | B002 | Nakuru |
| S005 | Hassan | Ass. Manager | 30000 | B004 | Mombasa |

"Note: The Primary Key for this staffs relation is BranchNo and StaffNo."

> ⚠ **Printed-data inconsistency — say this on the script.** Row 2 and row 4 are **completely identical** (S005/Hassan/Ass. Manager/30000/B004/Mombasa). A relation cannot contain duplicate tuples, and in particular the declared composite primary key {StaffNo, BranchNo} = {S005, B004} is duplicated, which violates entity integrity. So *as printed the table is not even a legal relation*. Handle it by writing: "the duplicate tuple (S005, B004) breaches the entity-integrity rule for the stated composite key; it is eliminated when the data is put into 1NF." Then proceed. Do not silently drop it — the removal itself is worth a mark.

**1NF (3 marks).** All attributes are already single-valued/atomic, so 1NF is achieved simply by removing the duplicate tuple:
```
STAFFS_1NF (StaffNo, BranchNo, Fname, Position, Salary, Branchaddress)   PK {StaffNo, BranchNo}
S002 B003 Kay    Manager      50000 Nairobi
S005 B004 Hassan Ass. Manager 30000 Mombasa
S007 B002 Jane   HR           45000 Nakuru
```
**FDs present:**
```
StaffNo  → Fname, Position, Salary        (partial — depends on part of PK)
BranchNo → Branchaddress                   (partial)
Position → Salary   (suggested by the data: Ass. Manager ↔ 30000; treat as a possible transitive dependency)
```
**2NF (3 marks)** — remove partial dependencies:
```
STAFF   (StaffNo PK, Fname, Position, Salary)
BRANCH  (BranchNo PK, Branchaddress)
STAFF_BRANCH (StaffNo FK, BranchNo FK)  PK {StaffNo, BranchNo}
```
(If you argue that a member of staff works at exactly one branch, you may instead keep `STAFF(StaffNo PK, Fname, Position, Salary, BranchNo FK)` and `BRANCH(BranchNo PK, Branchaddress)` — state your assumption; both are accepted, the second is the Connolly & Begg house style.)

**3NF (3 marks)** — remove transitive dependencies. If you accept `Position → Salary` (all Ass. Managers earn 30000), then Salary depends on the key only through Position:
```
STAFF    (StaffNo PK, Fname, Position FK, BranchNo FK)
POSITION (Position PK, Salary)
BRANCH   (BranchNo PK, Branchaddress)
```
If you reject `Position → Salary` (salary is individual and the coincidence is due to the duplicate row), then the 2NF relations are **already in 3NF** — say which reading you have taken. Either answer scores if the reasoning is written down.

---

### 4.3 P6's `RegNo / Courses / Grades` table — not even 1NF (P6 Q3f: 2 + 4 marks)

**As printed:**

| RegNo | Name | Email | Courses | Grades |
|---|---|---|---|---|
| 100111 | Doe | doe@usna.edu | NN204, S1204, IT221 | 2,3,3 |
| 092244 | Smith | smith@usna.edu | SM223, EE301 | 4,4 |
| 113221 | Black | black@usna.edu | SI204 | 3 |
| 090112 | Johnson | johnson@usna.edu | NN204, SI204, IT221 | 4,2,3 |

**Answer (a) — normal form:** the relation is **not in 1NF (it is "un-normalized")** because `Courses` and `Grades` are **multi-valued/repeating groups** — a single cell holds several values, and worse, the meaning depends on *positional pairing* between the two lists (Doe's NN204→2, S1204→3, IT221→3), which the relational model cannot enforce.

> ⚠ Minor typo in the printed data: row 1 has `S1204` (digit one) while row 3 has `SI204` (letter I) — almost certainly the same course. Note it and treat them as `SI204`.

**Answer (b) — decompose:** flatten the repeating group into one row per (student, course) pair, then remove the partial dependency:
```
STUDENT   (RegNo PK, Name, Email)
ENROLMENT (RegNo FK, CourseCode, Grade)   PK {RegNo, CourseCode}
```
```
STUDENT:   100111 Doe     doe@usna.edu
           092244 Smith   smith@usna.edu
           113221 Black   black@usna.edu
           090112 Johnson johnson@usna.edu

ENROLMENT: (100111,NN204,2) (100111,SI204,3) (100111,IT221,3)
           (092244,SM223,4) (092244,EE301,4)
           (113221,SI204,3)
           (090112,NN204,4) (090112,SI204,2) (090112,IT221,3)
```
Both relations are in 3NF (single-attribute or full-composite dependency; no transitive dependency). If a `COURSE(CourseCode PK, CourseName, Credits)` relation is wanted for completeness, add it and note that the paper gives no course attributes to populate it.

---

### 4.4 Suppliers / Parts / Catalog — the full SQL set ★ GUARANTEED

Schema as printed (P1, P2, P3, P7 give datatypes; P6 omits them):
```
Suppliers (sid: integer, sname: varchar, address: string)
Parts     (pid: integer, pname: varchar, color: varchar)
Catalog   (sid: integer, pid: integer, cost: real)
```

**(a) Create the relations, respecting PKs and FKs** (P3 Q4c-i, 6 marks — create parents first!):
```sql
CREATE DATABASE Supplies;
USE Supplies;

CREATE TABLE Suppliers (
    sid      INT          PRIMARY KEY,
    sname    VARCHAR(50)  NOT NULL,
    address  VARCHAR(100)
);

CREATE TABLE Parts (
    pid    INT          PRIMARY KEY,
    pname  VARCHAR(50)  NOT NULL,
    color  VARCHAR(20)
);

CREATE TABLE Catalog (
    sid   INT,
    pid   INT,
    cost  DECIMAL(10,2),                 -- 'real' → FLOAT/REAL also accepted
    PRIMARY KEY (sid, pid),              -- composite key: a supplier prices a part once
    FOREIGN KEY (sid) REFERENCES Suppliers(sid),
    FOREIGN KEY (pid) REFERENCES Parts(pid)
);
```
**(b) All parts of a given colour** (P1 blue, P2 red, P7 Blue):
```sql
SELECT * FROM Parts WHERE color = 'Blue';
```
**(c) Parts and their cost supplied by supplier James / Peter / John:**
```sql
SELECT P.pname, C.cost
FROM   Parts P
JOIN   Catalog C   ON P.pid = C.pid
JOIN   Suppliers S ON S.sid = C.sid
WHERE  S.sname = 'James';
```
**(d) All suppliers who have supplied a named part (Nails / Hammer / Bolt):**
```sql
SELECT DISTINCT S.sname
FROM   Suppliers S
JOIN   Catalog C ON S.sid = C.sid
JOIN   Parts   P ON P.pid = C.pid
WHERE  P.pname = 'Nails';
```
**(e) Part names + supplier names for all parts "of the type bolt"** (P1 Q4e-i, P2, P3):
```sql
SELECT P.pname, S.sname
FROM   Parts P
JOIN   Catalog C   ON P.pid = C.pid
JOIN   Suppliers S ON S.sid = C.sid
WHERE  P.pname LIKE '%bolt%';     -- 'type bolt' is loose wording; LIKE is safer than '='
```
**(f) Details of part id 1020 / remove part id 2020:**
```sql
SELECT * FROM Parts WHERE pid = 1020;

DELETE FROM Catalog WHERE pid = 2020;   -- child rows first, or the FK blocks you
DELETE FROM Parts   WHERE pid = 2020;
```
**(g) Number of parts available** (P1, P2, P3, P6, P7):
```sql
SELECT COUNT(*) AS TotalParts FROM Parts;
```
> Note: the schema stores no quantity-in-stock column, so "number of parts available" can only mean the number of part *rows*. Say so in one line — it shows you read the schema. (If they wanted distinct parts actually catalogued: `SELECT COUNT(DISTINCT pid) FROM Catalog;`)

**(h) Delete all the data inside Parts** (P1, P2, P3):
```sql
DELETE FROM Parts;        -- DML, row-by-row, can be rolled back, WHERE-able
-- or
TRUNCATE TABLE Parts;     -- DDL, faster, resets identity, cannot be rolled back
```
FK caution: with `Catalog` referencing `Parts`, you must empty `Catalog` first (or use `ON DELETE CASCADE`). This is exactly the P4 "DELETE vs TRUNCATE" question in disguise — link the two.

**(i) Record the details of two new suppliers** (P6, P7):
```sql
INSERT INTO Suppliers (sid, sname, address) VALUES
    (101, 'Kamau Hardware', 'Nakuru'),
    (102, 'Achieng Traders', 'Kisumu');
```
**(j) Set the primary key of Parts using ALTER** (P6, P7):
```sql
ALTER TABLE Parts ADD CONSTRAINT pk_parts PRIMARY KEY (pid);
```
**(k) Change attribute `pname` to `p_desc`** (P6):
```sql
ALTER TABLE Parts RENAME COLUMN pname TO p_desc;        -- MySQL 8+, Oracle, PostgreSQL
-- MySQL 5.x alternative:
ALTER TABLE Parts CHANGE pname p_desc VARCHAR(50);
```
**(l) "Show all parts with the name Bolt and Nuts"** (P6 Q4f-i, 2 marks):
```sql
SELECT * FROM Parts WHERE pname IN ('Bolt', 'Nuts');
```
> ⚠ The English word "and" here means **OR/IN**, not `AND`. `WHERE pname='Bolt' AND pname='Nuts'` returns zero rows — a classic trap; write `IN`.

**(m) Nested-query variant (P5/P8 Q3c — the rubric says "write *nested* queries", so use subqueries, not joins).** Schema: `Supplier(id, name, city)`, `Parts(pno, pname, pdescription)`, `Supply(id, pno, cost)`.
```sql
-- i) names of the parts supplied by "Kamau"
SELECT pname FROM Parts
WHERE  pno IN (SELECT pno FROM Supply
               WHERE id IN (SELECT id FROM Supplier WHERE name = 'Kamau'));

-- ii) names of suppliers who supply "Nuts"
SELECT name FROM Supplier
WHERE  id IN (SELECT id FROM Supply
              WHERE pno IN (SELECT pno FROM Parts WHERE pname = 'Nuts'));

-- iii) cost of bolts supplied by Mache Hardware suppliers
SELECT cost FROM Supply
WHERE  pno IN (SELECT pno FROM Parts    WHERE pname = 'Bolts')
  AND  id  IN (SELECT id  FROM Supplier WHERE name  = 'Mache Hardware');
```

**Chen ERD for the schema (4 marks, asked in P1, P2, P3, P6, P7):**
```
 ┌──────────┐        ◇ Catalog ◇        ┌───────┐
 │ Suppliers│1 ────< (relationship) >──── N│ Parts │
 └──────────┘         (cost)              └───────┘
```
Draw it properly in Chen style: **rectangles** Suppliers and Parts; a **diamond** labelled `Catalog`/`Supplies` between them; `cost` as an **oval attached to the diamond** (it is a relationship attribute); ovals `sid`(underlined), `sname`, `address` on Suppliers; `pid`(underlined), `pname`, `color` on Parts; multiplicity **M:N** on the two connecting lines (P6 explicitly asks for "example multiplicities"). Note in words: because Catalog is many-to-many with its own attribute, it becomes a bridge/associative relation with composite key {sid, pid}.

---

### 4.5 SALESPERSON + ORDERS SQL ★ HIGH-FREQUENCY (P1, P2, P6, P7)

```
SALESPERSON (Name, Age, PercentOfQuota, Salary)
ORDERS      (Number, CustName, SalespersonName, Amount)
```
**(a) Create a database called Employees** (1 mark):
```sql
CREATE DATABASE Employees;
USE Employees;
```
**(b) Create both relations** (4 marks):
```sql
CREATE TABLE SALESPERSON (
    Name           VARCHAR(50)   PRIMARY KEY,
    Age            INT,
    PercentOfQuota DECIMAL(5,2),
    Salary         DECIMAL(10,2)
);

CREATE TABLE ORDERS (
    `Number`        INT          PRIMARY KEY,   -- quote it: NUMBER is reserved in Oracle
    CustName        VARCHAR(50),
    SalespersonName VARCHAR(50),
    Amount          DECIMAL(10,2),
    FOREIGN KEY (SalespersonName) REFERENCES SALESPERSON(Name)
);
```
Marks come from: correct datatypes, PK on each table, the FK linking ORDERS.SalespersonName → SALESPERSON.Name. (Flag in one line that keying a person by `Name` is poor design — a `SalespersonID` surrogate would be better — but the question's schema forces it.)

**(c) Names of all salespeople under 30 percent of quota** (2 marks):
```sql
SELECT Name FROM SALESPERSON WHERE PercentOfQuota < 30;
```
**(d) Earn more than 49999 and less than 100000** (2 marks; P7 repeats this verbatim):
```sql
SELECT Name FROM SALESPERSON WHERE Salary > 49999 AND Salary < 100000;
```
**(e) Percent of quota greater than 49 and less than 60, using BETWEEN** (2 marks):
```sql
SELECT Name FROM SALESPERSON WHERE PercentOfQuota BETWEEN 50 AND 59;
```
> ⚠ **Logical trap to flag on the script.** `BETWEEN` is **inclusive** on both endpoints, so `BETWEEN 49 AND 60` would also return rows with exactly 49 and exactly 60, which the wording ("greater than 49 … less than 60") excludes. Write one line: "assuming PercentOfQuota holds whole numbers, the inclusive range 50–59 is equivalent to >49 AND <60; if fractional values are stored, BETWEEN cannot express a strict inequality and `> 49 AND < 60` must be used." That sentence is worth more than the query.

**(f) Salespeople who HAVE an order with Abernathy Construction / Kabarak University / ABC Bank** (2 marks):
```sql
SELECT DISTINCT S.Name
FROM   SALESPERSON S
JOIN   ORDERS O ON S.Name = O.SalespersonName
WHERE  O.CustName = 'Abernathy Construction';
```
**(g) Names and salary of salespeople who do NOT have an order with Abernathy Construction / KCB Bank, ascending salary** (2 marks):
```sql
SELECT Name, Salary
FROM   SALESPERSON
WHERE  Name NOT IN (SELECT SalespersonName FROM ORDERS
                    WHERE CustName = 'Abernathy Construction')
ORDER  BY Salary ASC;
```
> Safer form to mention (1 extra mark for rigour): if `SalespersonName` can be NULL, `NOT IN` returns no rows at all, so use
> `WHERE NOT EXISTS (SELECT 1 FROM ORDERS O WHERE O.SalespersonName = S.Name AND O.CustName='Abernathy Construction')`.

**(h) Change/increase the salary of a named salesperson** (P6: Peter → 100,000; P7: John → 50,000):
```sql
UPDATE SALESPERSON SET Salary = 100000 WHERE Name = 'Peter';
UPDATE SALESPERSON SET Salary =  50000 WHERE Name = 'John';
```
(P6's wording "increase the salary … to 100,000" is a *set to*, not an add; if you read it as an increment you would write `SET Salary = Salary + 100000` — state which reading you used.)

**(i) Create the ORDERS relation only** (P6, 2 marks): the `CREATE TABLE ORDERS` block above.

---

### 4.6 The `Module` relation SQL ★ HIGH-FREQUENCY (P1, P2, P3)

**As printed (7 rows):**

| ModuleName | Level | CourseCode | StaffNo |
|---|---|---|---|
| Relational Database Systems | 1 | CSD | 234 |
| Relational Database Design | 1 | CSD | 234 |
| Deductive Databases | 3 | CSD | 345 |
| Object-Oriented Databases | 3 | CSD | 345 |
| Distributed Database Systems | 2 | CSD | 237 |
| Intro to Business | 1 | BSD | 123 |
| Basic Accountancy | 1 | BSD | 145 |

**(a) Create a database called Courses (P1) / Units (P2)** — 1 mark:
```sql
CREATE DATABASE Courses;   -- P2: CREATE DATABASE Units;
```
**(b) Add a new module (P2 names it "Marketing")** — 2 marks:
```sql
INSERT INTO Module (ModuleName, Level, CourseCode, StaffNo)
VALUES ('Marketing', 1, 'BSD', 150);
```
**(c) All modules whose names end with S** — 2 marks:
```sql
SELECT * FROM Module WHERE ModuleName LIKE '%S';
```
Result on the printed data — **5 rows**, and be careful, this is the trap:
`Relational Database System**s**`, `Deductive Database**s**`, `Object-Oriented Database**s**`, `Distributed Database System**s**`, **and `Intro to Busines**s**`** (Business ends in "s"). Not matched: *Relational Database Design*, *Basic Accountancy*.
> Note on collation: MySQL's default collation is case-insensitive so `'%S'` matches lowercase "s". In a case-sensitive DBMS (or Oracle) you would need `LIKE '%s'` or `WHERE UPPER(ModuleName) LIKE '%S'`. Write that sentence — it converts a 2-mark answer into a full-credit one.

**(d) Count the number of modules in each level** — 2 marks:
```sql
SELECT Level, COUNT(*) AS NoOfModules
FROM   Module
GROUP  BY Level;
```
Result on the printed data (before any INSERT):
```
Level 1 → 4   (Relational DB Systems, Relational DB Design, Intro to Business, Basic Accountancy)
Level 2 → 1   (Distributed Database Systems)
Level 3 → 2   (Deductive Databases, Object-Oriented Databases)
```
Check: 4 + 1 + 2 = 7 rows ✔ (matches the seven printed rows).

**(e) Remove the module "Intro to Business" (P1, P3) / "Basic Accountancy" (P2)** — 2 marks:
```sql
DELETE FROM Module WHERE ModuleName = 'Intro to Business';
```
> The relation declares no primary key; `ModuleName` is the natural candidate key here, so the DELETE is safe. Mention that `Level` and `CourseCode` are not unique so they must not be used as delete predicates.

---

### 4.7 EMPLOYEE / STUDENT / teams DDL family ★ GUARANTEED (P3, P6, P7, P9)

**P6 Q1b — `EMPLOYEE (EmpID, Fname, Lname, Age, Salary, DeptID)`, six statements, 2 marks each:**
```sql
-- i) create a database called COMPANY
CREATE DATABASE COMPANY;
USE COMPANY;

-- ii) create the EMPLOYEE relation
CREATE TABLE EMPLOYEE (
    EmpID  INT          PRIMARY KEY,
    Fname  VARCHAR(30)  NOT NULL,
    Lname  VARCHAR(30)  NOT NULL,
    Age    INT,
    Salary DECIMAL(10,2),
    DeptID INT
);

-- iii) rename attribute Fname as FirstName
ALTER TABLE EMPLOYEE RENAME COLUMN Fname TO FirstName;     -- MySQL 8+/Oracle/Postgres
-- MySQL 5.x: ALTER TABLE EMPLOYEE CHANGE Fname FirstName VARCHAR(30);

-- iv) remove the table EMPLOYEE
DROP TABLE EMPLOYEE;

-- v) "show all students belonging to department Id 120 and 140"
SELECT * FROM EMPLOYEE WHERE DeptID IN (120, 140);

-- vi) total number of employees
SELECT COUNT(*) AS TotalEmployees FROM EMPLOYEE;
```
> ⚠ **Two printed-paper problems to flag.** (1) Part (v) says "**students**" but the only relation given is EMPLOYEE — a copy-paste slip; answer against EMPLOYEE and say so. (2) Parts (iv) and (v)/(vi) are in the wrong order: once you `DROP TABLE EMPLOYEE`, the subsequent SELECTs cannot run. Write "assuming each statement is evaluated independently of (iv)". Both notes cost one line and protect all six marks.
> (3) P7 prints the same block under the heading "relation schema of the **Salesperson** relation: **EMPLOYEE**(EmpID, Fname, Lname, Age, Position, DeptID)" — another mislabel. Use the attribute list, ignore the heading.

**P3 Q1e — `EMPLOYEE (EmpNo, Ename, Job, Hire_date, Salary, Commission, DeptNo)`:**
```sql
CREATE DATABASE Question1;
USE Question1;

CREATE TABLE EMPLOYEE (
    EmpNo      INT           PRIMARY KEY,
    Ename      VARCHAR(30)   NOT NULL,
    Job        VARCHAR(30),
    Hire_date  DATE,
    Salary     DECIMAL(10,2),
    Commission DECIMAL(10,2),
    DeptNo     INT
);

ALTER TABLE EMPLOYEE ADD Dependents INT;                  -- new column
ALTER TABLE EMPLOYEE RENAME COLUMN Ename TO EmployeeName;
DROP TABLE EMPLOYEE;
```
**P6 STUDENT queries — `STUDENT (StudID, Fname, Lname, Age, School, DeptID)`:**
```sql
SELECT Fname, Lname FROM STUDENT WHERE Age < 30;
DELETE FROM STUDENT WHERE Fname = 'John';          -- add AND Lname='…' in practice: names aren't unique
SELECT * FROM STUDENT WHERE Age BETWEEN 18 AND 30;
```

**P7 EMPLOYEE queries (different relation and different query targets — do not confuse with P6 above) — `EMPLOYEE (EmpID, Fname, Lname, Age, Position, DeptID)`:**
```sql
SELECT Fname, Lname FROM EMPLOYEE WHERE Age < 30;
DELETE FROM EMPLOYEE WHERE Fname = 'James';         -- P7 names the employee 'James', not 'John'
SELECT Name FROM SALESPERSON WHERE Salary > 49999 AND Salary < 100000;  -- a salary filter, not an age BETWEEN
```
> ⚠ P7's third sub-part is worded "Show the names of all salespeople who earn more than 49999 and less than 100000" under the same EMPLOYEE-labelled block (another of P7's mislabels, per §4.7's earlier note) — it is a salary range query, not a BETWEEN-on-age query, and it duplicates the SALESPERSON archetype in §4.5(d) rather than extending the EMPLOYEE/STUDENT pattern. Answer it against whichever relation the question actually names.
**P9 Q1d — create the `teams` table from the field specification (4 marks):**

| Fieldname | Datatype | Size | Required |
|---|---|---|---|
| Team_ID | Number | 10 | Primary key |
| Fname | Text | 20 | |
| Credit_status | Number | 4 | |
| Date_Reg | Date | | |

```sql
CREATE TABLE teams (
    Team_ID       NUMBER(10)    PRIMARY KEY,   -- Oracle style; MySQL: INT NOT NULL PRIMARY KEY
    Fname         VARCHAR2(20),                -- MySQL: VARCHAR(20)
    Credit_status NUMBER(4),                   -- MySQL: INT
    Date_Reg      DATE
);
```
Marks: one for CREATE TABLE syntax, one for correct datatype+size mapping (Text→VARCHAR/VARCHAR2, Number→NUMBER/INT, Date→DATE), one for the PRIMARY KEY constraint, one for correct termination/overall correctness. Note that PRIMARY KEY implies NOT NULL + UNIQUE, which is what "Required: Primary key" means.

**P3 Q2d — Library, `BOOK (BookId, Title, PublisherName)` / `PUBLISHER (Name, Address, Phone)` with PublisherName a foreign key:**
```sql
CREATE DATABASE Library;
USE Library;

CREATE TABLE PUBLISHER (                    -- parent FIRST
    Name    VARCHAR(50) PRIMARY KEY,
    Address VARCHAR(100),
    Phone   VARCHAR(20)                     -- VARCHAR, not INT: leading zeros/'+'/spaces
);

CREATE TABLE BOOK (
    BookId        INT          PRIMARY KEY,
    Title         VARCHAR(100) NOT NULL,
    PublisherName VARCHAR(50),
    FOREIGN KEY (PublisherName) REFERENCES PUBLISHER(Name)
);

SELECT * FROM BOOK WHERE PublisherName = 'McGrawLL';

-- "modify the Book relation in order to set the foreign key"
ALTER TABLE BOOK
  ADD CONSTRAINT fk_book_publisher
  FOREIGN KEY (PublisherName) REFERENCES PUBLISHER(Name);
```

---

### 4.8 P5/P8 Employee relation — CONCAT and the **5% increment arithmetic** ★ (2/9 but pure marks)

**As printed:**

| Emplno | Fname | Lname | Starting_Salary |
|---|---|---|---|
| Empl001 | Tulizo | Mariam | 45,660.00 |
| Empl002 | Japheth | Samwel | 54,000.00 |
| Empl003 | Wangio | Muganda | 34,900.00 |

**(ii) Create two additional fields (2 marks):**
```sql
ALTER TABLE Employee
  ADD Full_name      VARCHAR(60),
  ADD Current_Salary DECIMAL(10,2);
-- Oracle single-statement form: ALTER TABLE Employee ADD (Full_name VARCHAR2(60), Current_Salary NUMBER(10,2));
```
**(iii) Single-row function to merge Fname and Lname, then post with UPDATE (2 marks):**
```sql
UPDATE Employee
SET    Full_name = CONCAT(Fname, ' ', Lname);
-- Oracle: SET Full_name = Fname || ' ' || Lname;
```
Resulting values: `Tulizo Mariam`, `Japheth Samwel`, `Wangio Muganda`.
(CONCAT is the *single-row* function the question wants — mention that it returns one value per row, unlike AVG which returns one value per group.)

**(iv) Update Current_Salary with a 5% increment of the starting salary (2 marks):**
```sql
UPDATE Employee
SET    Current_Salary = Starting_Salary * 1.05;
```
Arithmetic, re-derived:
```
Empl001: 45,660.00 × 1.05 = 45,660 + 2,283.00 = 47,943.00
Empl002: 54,000.00 × 1.05 = 54,000 + 2,700.00 = 56,700.00
Empl003: 34,900.00 × 1.05 = 34,900 + 1,745.00 = 36,645.00
```
Show the table of results — the question says "for each employee", so a result table is expected alongside the statement. Equivalent form: `Starting_Salary + (Starting_Salary * 5/100)`; also acceptable: `Starting_Salary * (1 + 0.05)`.

> Storage note worth a mark: the printed salaries contain commas (`45,660.00`). Comma-formatted values are *display* formatting; the column must be numeric (`DECIMAL/NUMBER`), never VARCHAR, or the multiplication fails.

---

### 4.9 P5/P8 Students fee-balance table ★ (AVG / LIKE / VIEW)

**As printed:**

| StudentNo | StudentName | Course | FeeBalance |
|---|---|---|---|
| S001 | Henry Paul | Compute Science | 3000.00 |
| S002 | Dedan Otieno | General Science | 3,660.00 |
| S003 | Sam Williams | Computer Forensics | 4,540.00 |
| S004 | Faith Alum | Compute Science | 30,980.00 |

**(i) Average of fee balances for all students (3 marks):**
```sql
SELECT AVG(FeeBalance) AS AverageFeeBalance FROM Students;
```
Arithmetic:
```
3,000.00 + 3,660.00 = 6,660.00
6,660.00 + 4,540.00 = 11,200.00
11,200.00 + 30,980.00 = 42,180.00
42,180.00 ÷ 4 = 10,545.00
```
**Average = 10,545.00.** (AVG is a *multiple-row / aggregate* function — say so, since the paper also asks single- vs multi-row.)

**(ii) Students whose fee balance is more than 12000 AND whose name contains the letter "a" (4 marks):**
```sql
SELECT * FROM Students
WHERE  FeeBalance > 12000
  AND  StudentName LIKE '%a%';
```
Evaluate on the printed data:
- Henry Paul — contains 'a' (Paul) ✔ but 3,000 ≤ 12,000 ✘
- Dedan Otieno — contains 'a' ✔ but 3,660 ✘
- Sam Williams — contains 'a' ✔ but 4,540 ✘
- Faith Alum — contains 'a' ✔ and 30,980 > 12,000 ✔ → **returned**

**Result: one row, S004 Faith Alum, Compute Science, 30,980.00.** Add the case note: on a case-sensitive collation you'd need `LOWER(StudentName) LIKE '%a%'` to also catch a capital "A" (e.g. "Alum").

**(iii) View for students doing computer science with StudentNo, StudentName, FeeBalance (5 marks):**
```sql
CREATE VIEW Student_feebal_view AS
SELECT StudentNo, StudentName, FeeBalance
FROM   Students
WHERE  Course = 'Compute Science';
```
> ⚠ **Printed-data typo — flag it.** The table spells the course "**Compute** Science" (rows S001 and S004), not "Computer Science". If you write `WHERE Course = 'Computer Science'` the view returns **zero rows** on the given data. Either match the printed spelling exactly (as above) or write `WHERE Course LIKE 'Comput%Science'` and state: "the source table misspells the course as 'Compute Science', so the predicate is written to match the stored value." Also note S003 is 'Computer **Forensics**' and must be excluded.

---

### 4.10 P5/P8 Books / Authors queries

Given (as printed):
```sql
CREATE TABLE Books  ( isbn char(20) primary key, bname char(50),
                      type ENUM('technical','fiction','self-help') );
CREATE TABLE Authors( idn char(9), isbn char(20), primary key (idn, isbn) );
```
```sql
-- i) add attribute publisher into Books (2 marks)
ALTER TABLE Books ADD publisher CHAR(50);

-- ii) idns of authors who have written ANY book that is NOT of type 'fiction' (3 marks)
SELECT DISTINCT A.idn
FROM   Authors A
JOIN   Books B ON A.isbn = B.isbn
WHERE  B.type <> 'fiction';
-- equivalent nested form:
-- SELECT DISTINCT idn FROM Authors
-- WHERE isbn IN (SELECT isbn FROM Books WHERE type <> 'fiction');

-- iii) isbns of books written by more than one author (2 marks)
SELECT isbn
FROM   Authors
GROUP  BY isbn
HAVING COUNT(idn) > 1;

-- iv) idns of authors with the number of books written by each (3 marks)
SELECT idn, COUNT(isbn) AS NoOfBooks
FROM   Authors
GROUP  BY idn;
```
Points that earn the marks: `DISTINCT` in (ii) because the join can duplicate an author; `HAVING` (not `WHERE`) in (iii) because the condition is on an aggregate; `GROUP BY` on the non-aggregated column in (iv).
> Schema observation worth stating: `Authors` stores only `idn`, no author name, so these questions can only return identifiers — you cannot return names, and the composite PK {idn, isbn} correctly models the M:N author–book relationship.

**`users` table (P5/P8 Q5b, 5 marks):**
```sql
CREATE TABLE users (
    id        INT UNSIGNED AUTO_INCREMENT PRIMARY KEY,  -- value supplied by the server
    username  VARCHAR(30)  NOT NULL UNIQUE,             -- appropriate string format
    password  CHAR(40)     NOT NULL,                    -- SHA-1 hex digest is always 40 chars
    reg_date  TIMESTAMP    DEFAULT CURRENT_TIMESTAMP    -- or DATETIME / DATE
);
```
Justify each choice in a phrase — that is where the 5 marks live: `AUTO_INCREMENT` (Oracle: `GENERATED ALWAYS AS IDENTITY` or a sequence) satisfies "value provided by the database server"; `CHAR(40)` (fixed length) because a SHA-1 digest is invariant in length — use `CHAR(64)` if you assume SHA-256, and say which you assumed; `TIMESTAMP DEFAULT CURRENT_TIMESTAMP` records registration automatically.

---

### 4.11 P4 Customers table — DISTINCT + ORDER BY, UPDATE, and a VIEW

**As printed:**
```
+----+----------+-----+-----------+----------+
| ID | NAME     | AGE | ADDRESS   | SALARY   |
|  1 | Kamau    |  32 | Nairobi   |  2000.00 |
|  2 | Otieno   |  25 | Nakuru    |  1500.00 |
|  3 | kansiime |  23 | Kampala   |  2000.00 |
```
(Q3e reprints the same table with a fourth row: `4 | Chaitali | 25 | Mumbai | 6500.00`.)

**(i) "What will the command do?" (2 marks)** for
```sql
SELECT DISTINCT salary FROM Customers ORDER BY salary;
```
It projects the `salary` column only, **eliminates duplicate salary values** (so the 2000.00 appearing twice is collapsed to a single row), and returns the remaining values sorted in **ascending** order (ASC is the default when no direction is given).

**(ii) "What will be the result (draw the table)" (3 marks):**
```
+----------+
| salary   |
+----------+
|  1500.00 |
|  2000.00 |
+----------+
```
Two rows. Derivation: raw salaries = {2000.00, 1500.00, 2000.00}; DISTINCT → {2000.00, 1500.00}; ORDER BY salary ASC → 1500.00 then 2000.00.

**(iii) Query that updates 'Nairobi' to 'Kota' (5 marks):**
```sql
UPDATE Customers
SET    ADDRESS = 'Kota'
WHERE  ADDRESS = 'Nairobi';
```
Say: the `WHERE` clause is essential — without it every row's ADDRESS is overwritten. Affects 1 row (ID 1, Kamau). Follow with `COMMIT;` if auto-commit is off (ties into the transactions archetype).

**(iv) Create a view holding name and age (P4 Q3e, 5 marks):**
```sql
CREATE VIEW customers_view AS
SELECT NAME, AGE
FROM   Customers;
```
Then `SELECT * FROM customers_view;` returns Kamau/32, Otieno/25, kansiime/23, Chaitali/25.

**P9's related item (Q1f, 3 marks) — distinguish the output of:**
```
A  SELECT DISTINCT (Grade) FROM employees
B  SELECT Grade FROM employees
```
A returns each **distinct** grade value **once** (a set of unique grades; NULL, if present, is returned once); B returns **one row per employee**, so grades repeat as many times as they occur and the row count equals the table's row count. Same column, different cardinality: |A| ≤ |B|. Neither is sorted unless ORDER BY is added; the parentheses round `(Grade)` are cosmetic — DISTINCT applies to the whole select list, not to one column like a function would.

---

### 4.12 P4 Persons / Items — INSERT, natural join ⚠ (the join returns nothing)

**As printed:**
```
PERSONS: (001, Mary, 723456785) (003, Ali, 734587633) (002, Nyasada, 777345679)
ITEMS:   (S012, Sugar, 005)     (R013, Rice, 004)     (B002, Banana, 006)
```
**(a) Insert the three values into both tables (5 marks):**
```sql
INSERT INTO PERSONS (PersonID, Name, Telephone) VALUES
  ('001', 'Mary',    '723456785'),
  ('003', 'Ali',     '734587633'),
  ('002', 'Nyasada', '777345679');

INSERT INTO ITEMS (ItemNo, ItemName, PersonID) VALUES
  ('S012', 'Sugar',  '005'),
  ('R013', 'Rice',   '004'),
  ('B002', 'Banana', '006');
```
Datatype note worth a mark: `PersonID` and `Telephone` must be **character** types — storing `'001'` as a number loses the leading zeros, and phone numbers are never arithmetic operands.

**(b) Define foreign key (2 marks):** see §5.

**(c) Command that joins the two tables naturally (5 marks):**
```sql
SELECT * FROM PERSONS NATURAL JOIN ITEMS;
-- equivalent explicit forms:
SELECT * FROM PERSONS P JOIN ITEMS I USING (PersonID);
SELECT * FROM PERSONS P, ITEMS I WHERE P.PersonID = I.PersonID;
```
**(d) "How would the table look like after joining (draw the table)" (3 marks):**

> ⚠ **The printed data makes the answer an EMPTY result set — this is almost certainly a typo in the paper, and you must say so rather than invent matching rows.** PERSONS holds PersonIDs {001, 003, 002}; ITEMS holds PersonIDs {005, 004, 006}. The two sets are **disjoint**, so the natural (inner) join on `PersonID` matches nothing:
> ```
> +----------+------+-----------+--------+----------+
> | PersonID | Name | Telephone | ItemNo | ItemName |
> +----------+------+-----------+--------+----------+
> (0 rows returned)
> ```
> **How to score full marks:** (1) draw the empty result with the correct **merged heading** — natural join outputs the shared column `PersonID` **once**, followed by the other columns of both tables; (2) state that ITEMS.PersonID values 004/005/006 have no matching parent row in PERSONS, so they would be **rejected outright by referential integrity** if the FK were declared — the sample data is inconsistent with the FK the question is about; (3) then, *labelled as your own assumption*, show what it would look like if ITEMS' PersonIDs were the intended 001/003/002, e.g. assuming Sugar→001, Rice→003, Banana→002:
> ```
> | 001 | Mary    | 723456785 | S012 | Sugar  |
> | 003 | Ali     | 734587633 | R013 | Rice   |
> | 002 | Nyasada | 777345679 | B002 | Banana |
> ```
> Also mention: a `LEFT JOIN`/`RIGHT JOIN` on the data *as printed* would return 3 rows with NULLs on one side — which is exactly the LEFT vs RIGHT JOIN question in P5/P8.

---

### 4.13 P9 Q3 — Employees Details SQL (the table itself is a missing image)

The five sub-parts are answerable as templates even though the extract `[pic]` is lost. Column names below are taken **from the question wording itself** (`EMP numbers, fname, sname, Basic pay, age`) — anything else would be a guess.
```sql
-- i) create the table above (5 marks) — template; use the exact columns/types shown in the image
CREATE TABLE employees (
    EMP_no    INT           PRIMARY KEY,
    fname     VARCHAR(30)   NOT NULL,
    sname     VARCHAR(30)   NOT NULL,
    age       INT,                       -- nullable: part (v) relies on NULL ages
    Basic_pay DECIMAL(10,2)
);

-- ii) remove from table employee KIMATHI (3 marks)
DELETE FROM employees WHERE sname = 'KIMATHI';

-- iii) Regina Kimberly is now married (4 marks) — a surname change
UPDATE employees
SET    sname = 'NEW_SURNAME'                 -- substitute the married name shown in the extract
WHERE  fname = 'Regina' AND sname = 'Kimberly';

-- iv) list EMP numbers, fname, sname and Basic pay (3 marks)
SELECT EMP_no, fname, sname, Basic_pay FROM employees;

-- v) all employees whose age is not supplied, using IS NULL explicitly (5 marks)
SELECT * FROM employees WHERE age IS NULL;
```
Part (v)'s marks are for the *explanation*: NULL means "unknown/not supplied", it is **not** zero and not an empty string; comparisons with NULL evaluate to UNKNOWN, so `WHERE age = NULL` returns no rows — only the `IS NULL` predicate works. Part (iii)'s marks are for using a `WHERE` that identifies exactly one row and for recognising that if a `marital_status` column exists it must be updated too (`SET sname='…', marital_status='Married'`) — **flag that you cannot see the column list.**

---

### 4.14 P9 Q1e — translate "Match" into an SQL table (figure-dependent)

The ER fragment is a lost `[pic]`. What you can still write for method marks:
```sql
CREATE TABLE Match (
    match_id     INT           PRIMARY KEY,
    match_date   DATE          NOT NULL,
    home_team_id INT           NOT NULL,
    away_team_id INT           NOT NULL,
    FOREIGN KEY (home_team_id) REFERENCES teams(Team_ID),
    FOREIGN KEY (away_team_id) REFERENCES teams(Team_ID),
    CHECK (home_team_id <> away_team_id)     -- a team cannot play itself
);

-- insert four rows (4 marks)
INSERT INTO Match (match_id, match_date, home_team_id, away_team_id) VALUES
 (1,'2024-03-01',10,11), (2,'2024-03-08',11,12),
 (3,'2024-03-15',12,10), (4,'2024-03-22',10,12);
```
**"Explain the meaning of `season_score` (1 mark):"** on a statistics schema, `season_score` is the **total/aggregate score a player (or team) has accumulated over a whole season** — i.e. a value obtained by summing the per-match scores. In ER terms it is a **derived attribute** (drawn with a dashed oval), because it can be computed from the stored match-level data rather than being stored independently; storing it would risk update anomalies unless maintained by a view or trigger. *State that you are reading it from the wording, because the diagram is not available.*

---

### 4.15 Recurring aggregate/count queries — quick reference

| Asked as | Statement |
|---|---|
| "Show the total number of the employees" (P6) | `SELECT COUNT(*) FROM EMPLOYEE;` |
| "Compute the number of parts available" (P1,P2,P3) / "Know the total number of parts" (P6,P7) | `SELECT COUNT(*) FROM Parts;` |
| "Count the number of modules in each level" (P1,P2,P3) | `SELECT Level, COUNT(*) FROM Module GROUP BY Level;` |
| "Average of fee balances" (P5,P8) | `SELECT AVG(FeeBalance) FROM Students;` → **10,545.00** |
| "isbns of books written by more than one author" (P5,P8) | `SELECT isbn FROM Authors GROUP BY isbn HAVING COUNT(*)>1;` |
| "number of books written by each author" (P5,P8) | `SELECT idn, COUNT(*) FROM Authors GROUP BY idn;` |

Remember the rule that earns marks repeatedly: **every non-aggregated column in the SELECT list must appear in the GROUP BY**; filters on raw rows go in `WHERE`, filters on aggregates go in `HAVING`.

---

## 5. Model theory / short-answer answers (scaled to the printed mark value)

### 5.1 ER attribute types — Chen notation (2 marks each; asked in P1, P2, P3, P4, P6, P7)

Draw **and** define; the marks split 1 for the symbol, 1 for the example.

| Concept | Chen symbol | Model wording + example |
|---|---|---|
| **Entity** | plain **rectangle** (double rectangle = weak entity) | A real-world "thing" of interest about which data is stored, e.g. `STUDENT`, `MODULE`. |
| **Attribute** | **oval** joined by a line to its entity | A property/characteristic describing an entity, e.g. `Age` of STUDENT. |
| **Key attribute** | oval with the name **underlined** | An attribute (or minimal set) whose value uniquely identifies each entity occurrence, e.g. `StudID`. |
| **Composite attribute** | oval with **child ovals** hanging off it | An attribute that can be subdivided into smaller, meaningful component attributes, e.g. `Name` → {Fname, Mname, Lname}, or `Address` → {Street, City, PostCode}. |
| **Multi-valued attribute** | **double oval** | An attribute that can hold **more than one value simultaneously** for a single entity occurrence, e.g. `PhoneNumber` of a STUDENT (home + mobile), or `Skills` of an EMPLOYEE. In the relational model it must be removed into its own relation (this is the 1NF rule). |
| **Derived attribute** | **dashed/broken oval** | An attribute whose value is **calculated from other stored values** rather than physically stored, e.g. `Age` derived from `DateOfBirth`, or `TotalCost` derived from quantity × price, or `season_score` summed from match scores. |

### 5.2 Properties of a normalized relation (P1, P2, P3, P4, P6, P7 — 2 to 4 marks; give 1 property per mark)

A **normalized relation** is a relation that has been progressively decomposed, using functional-dependency analysis, so that it contains no redundant data and is free of insertion, update and deletion anomalies (typically at least 3NF). Its properties:
1. **Each cell contains exactly one atomic value** — no repeating groups or multi-valued attributes.
2. **Each attribute has a distinct name**, and all values in a column are drawn from the same domain.
3. **Every tuple (row) is unique** — guaranteed by a primary key; no duplicate rows.
4. **The order of tuples is immaterial**, and the order of attributes is immaterial.
5. **Every non-key attribute is functionally dependent on the whole primary key and nothing but the key** — no partial and no transitive dependencies.
6. Relationships between relations are represented **only by foreign-key values**, not by repeated descriptive data.

### 5.3 Integrity constraints — explain two types (4 marks, 2 each; P1, P2, P3, P6, P7, P9)

**Definition (2-mark version):** Integrity constraints are rules declared in the schema that the DBMS enforces automatically on every insert, update and delete, so that the data in the database remains **accurate, valid and consistent** with the real world it models.

**Type 1 — Entity integrity:** the primary key of every relation must be **unique and not NULL** in every tuple. Mechanism: because the PK is the sole means of identifying a tuple, a NULL or duplicated PK would make rows unidentifiable/indistinguishable. Example: two employees cannot both have `EmpID = 101`, and no employee may have a missing `EmpID`.

**Type 2 — Referential integrity:** if a relation contains a **foreign key**, then every non-NULL foreign-key value must match an existing primary-key value in the referenced (parent) relation. Mechanism: the DBMS rejects an INSERT of a child row with an unmatched parent, and on deletion of a parent applies the declared action — RESTRICT/NO ACTION, CASCADE, SET NULL or SET DEFAULT. Example: `ORDERS.SalespersonName` must name a salesperson who exists in `SALESPERSON`; `ITEMS.PersonID = '005'` in P4 would be **rejected** because no such PERSON exists (see §4.12).

Other types you can offer instead: **domain integrity** (each value must come from the declared datatype/CHECK/NOT NULL/DEFAULT domain, e.g. `Age` must be a positive integer, `type` must be one of 'technical','fiction','self-help'), **key/uniqueness constraints** on candidate keys, and **general/enterprise (semantic) constraints** encoded as CHECKs, assertions or triggers, e.g. "a lecturer may not tutor more than 20 students".

### 5.4 The three-level ANSI-SPARC architecture + data independence (up to 6 marks; P1, P2, P4, P5, P8, P9)

**Diagram to draw:**
```
   Users:      User1   User2      User3   User4
                 │       │          │       │
   EXTERNAL   [View 1]  [View 2]  [View 3]        ← many external schemas
   LEVEL          └────────┴─────────┘
                            │  ← logical data independence
   CONCEPTUAL        [ Conceptual schema ]        ← one community logical view:
   LEVEL             entities, attributes,           all entities/relationships/constraints
                     relationships, constraints
                            │  ← physical data independence
   INTERNAL          [ Internal schema ]          ← files, indexes, record layout,
   LEVEL                                             compression, access paths
                            │
                   [ Physical database on disk ]
```
**Explain each level (2 marks each):**
- **External level (view level):** how individual users or application programs see the data. There are *many* external schemas, each showing only the subset relevant to that user group and possibly renaming/deriving data. It provides security (users cannot see what is not in their view) and simplicity.
- **Conceptual level (logical level):** a single, complete, DBMS-independent description of *what* data is stored for the whole enterprise — all entities, attributes, relationships, integrity constraints and security rules — but with no storage detail. It is the database designer's/DBA's view.
- **Internal level (physical level):** *how* the data is actually stored — file organisation, record and field representation, indexes, hashing, clustering, compression and encryption. It is DBMS- and platform-specific.

**Logical data independence (2 marks):** the capacity to change the **conceptual schema** — e.g. add a new entity or attribute, split a relation — **without having to change the external schemas or rewrite the application programs**, so long as the existing views can still be derived. Achieved by the external/conceptual mapping.

**Physical data independence (2 marks):** the capacity to change the **internal schema** — e.g. add an index, move files to another disk, change the file organisation from heap to hash, reorganise for performance — **without changing the conceptual schema or the applications**. Achieved by the conceptual/internal mapping. This is the more easily achieved of the two.

**P9's "three-tier database architecture" (6 marks)** is the *client/server* variant — draw and label:
```
 [ Presentation / Client tier ]  browser or thin client: UI only, no data logic
              ↕ network
 [ Application / Middle tier ]   business logic, application server, connection pooling
              ↕ network
 [ Data / Database server tier ] DBMS, storage, query processing, integrity & security
```
Advantages to cite: thin, cheap-to-maintain clients; centralised business logic (deploy once, not per desktop); better scalability via load-balanced middle tiers and connection pooling; improved security (clients never talk directly to the DBMS); easier integration of heterogeneous data sources.

**P9's "two circumstances that would make organizations implement a client–server database architecture" (4 marks):** (i) when **many concurrent users at dispersed locations** must share one consistent, centrally controlled database — the server enforces concurrency control, backup and integrity in one place instead of each PC holding its own copy; (ii) when **security, backup and administration must be centralised** for compliance/audit reasons; (iii) when workload demands **scalability** — processing can be offloaded to a powerful server while cheap clients handle presentation, and the server can be upgraded without touching client machines; (iv) when the organisation needs **application–data separation** so that heterogeneous clients (web, mobile, desktop) can all reach the same data through a standard interface. Any two, each explained with the mechanism, gets the 4 marks.

### 5.5 File-based approach: diagram, limitations, program–data dependence (P1, P2, P3)

**Diagram (3 marks) — draw this:**
```
 Sales Dept:    Sales programs      →  [ Sales files:    Customer, Order ]
 Contracts:     Contracts programs  →  [ Contract files: Customer, Property ]
 Payroll:       Payroll programs    →  [ Payroll files:  Employee ]
```
Each department owns and defines its own files; the file definition is embedded *inside* each program; there is no central management, and `Customer` data is duplicated in two places.

**Definition:** a file-based system is a collection of application programs that each perform services for end users (reports, updates), where **each program defines and manages its own data files** — there is no DBMS mediating access.

**Limitations (2 marks — give any two, named and explained):**
1. **Data duplication / redundancy** — the same item (e.g. customer address) is held in several departments' files, wasting space and, worse, allowing the copies to disagree (**loss of data integrity/inconsistency**).
2. **Separation and isolation of data** — related data sits in separate files owned by separate programs, so cross-departmental queries are very hard; a programmer must synchronise files manually.
3. **Program–data dependence** — see below.
4. **Incompatible file formats** — files written by a COBOL program and a C program have different structures, so ad-hoc data sharing needs conversion programs.
5. **Fixed queries / explosion of application programs** — every new information request needs a new program written by a programmer; there is no ad-hoc query facility.
6. No centralised **security, concurrency control, backup/recovery or standards enforcement**.

**Program–data dependence (2 marks):** in a file-based system the **physical structure and storage format of the data file (record layout, field types, field order, field lengths) is written into the code of every program that uses that file.** Consequently **any change to the file structure forces every one of those programs to be located, modified, recompiled and retested** — e.g. widening a postcode field from 6 to 8 characters breaks all programs reading that file. The data cannot be changed independently of the programs, so maintenance cost is high and change is resisted.

**Program–data independence in the database approach (P3, 2 marks):** the DBMS holds the description of the data (structure, types, constraints) **separately from the applications, in the system catalogue / data dictionary**; programs refer to data by *name* through the DBMS, not by physical layout. Therefore the internal storage structure can be changed (or a new attribute added) **without altering the application programs** — this is precisely what the three-level architecture's two mappings deliver (§5.4).

### 5.6 Cardinality, existence, degree, optionality (P1, P2, P3, P4, P7, P9)

- **Degree of a relationship (2 marks):** the **number of participating entity types** in the relationship. Unary/recursive = 1 (`EMPLOYEE supervises EMPLOYEE`), binary = 2 (`STUDENT enrols in MODULE`), ternary = 3 (`LECTURER–MODULE–ROOM`). *(Do not confuse with "degree of a relation" = number of attributes/columns.)*
- **Cardinality (2 marks):** the **maximum number of occurrences of one entity that may be associated with a single occurrence of the other entity** — i.e. the multiplicity ratio 1:1, 1:N (one-to-many) or M:N (many-to-many). Example: one DEPARTMENT offers many COURSEs but a COURSE is offered by one DEPARTMENT → 1:N.
- **Existence / optionality (2 marks):** whether participation is **mandatory or optional** — the *minimum* number of occurrences (1 = mandatory/total participation, 0 = optional/partial). Example: "a PROJECT **must** have at least one EMPLOYEE assigned" is mandatory participation for PROJECT; "an EMPLOYEE **may or may not** be assigned to a project" is optional participation for EMPLOYEE. In crow's-foot notation optionality is drawn as a **circle (0)** and mandatory as a **stroke (1)** next to the crow's foot; in UML/min-max notation it is written `0..*` vs `1..*`.
- **Contrast statement for the "differentiate" wording (4 marks):** cardinality answers *"at most how many?"* and fixes the maximum (1 or many), whereas existence/optionality answers *"at least how many — is it compulsory?"* and fixes the minimum (0 or 1). Together they give the full multiplicity, e.g. `1..1` : `0..*`.
- **Cardinality ratios with examples (P5/P8, 6 marks — 2 each):**
  - **1:N** — one DEPARTMENT employs many EMPLOYEEs; each employee works in exactly one department. Implemented by putting the parent's PK as a FK in the child relation.
  - **M:1** — the same relationship read from the other side: many EMPLOYEEs work for one DEPARTMENT.
  - **M:N** — many STUDENTs take many MODULEs. Cannot be implemented directly; it requires an **intersection/bridge relation** (e.g. `ENROLMENT(StudID, ModuleCode, Grade)`) with a composite key made of the two foreign keys — exactly what `Catalog(sid, pid, cost)` is.

### 5.7 Unary (recursive) relationship (P1, P2, P6, P7 — 2 to 3 marks)

**Description:** a unary (recursive) relationship is a relationship of **degree one** — a single entity type participates in the relationship **with itself**, so both ends of the relationship line connect to the same rectangle. Each participant is given a **role name** to disambiguate the two ends.

**Example diagram + explanation:**
```
        ┌──────────┐
        │ EMPLOYEE │──┐
        └──────────┘  │  "supervises"   (1 : N, optional at both ends)
             ▲        │
             └────────┘
   roles:  supervisor (1)  —  supervisee (N)
```
"One EMPLOYEE supervises many EMPLOYEEs, and each EMPLOYEE is supervised by at most one EMPLOYEE." Implemented by a foreign key inside the same relation: `EMPLOYEE(EmpID PK, Name, SupervisorID FK → EMPLOYEE.EmpID)`, which must be nullable because the top manager has no supervisor. Other valid examples: `COURSE is a prerequisite of COURSE` (M:N recursive, needing a bridge relation `PREREQ(CourseNo, PrereqNo)` — this is exactly P9's Q4-B scenario), `PERSON is married to PERSON` (1:1 recursive), `PART contains PART` (bill of materials, M:N).

### 5.8 Three types of functional dependency (P1, P2, P6, P7 — 3 marks, 1 each)

A **functional dependency** A → B means: for every value of A there is exactly one associated value of B (A *determines* B).
1. **Full functional dependency** — B is dependent on the *whole* of composite determinant A and not on any proper subset of it. `{CourseNo, StudentName} → Grade`. (Required for 2NF.)
2. **Partial functional dependency** — B depends on only *part* of a composite primary key. `CourseNo → CourseName` where the key is {CourseNo, StudentName}. (Must be removed to reach 2NF.)
3. **Transitive functional dependency** — A → B and B → C, so A → C indirectly, where B is not a candidate key. `StaffNo → Position` and `Position → Salary`, hence `StaffNo → Salary` transitively. (Must be removed to reach 3NF.)

Bonus terms you can add: **trivial** dependency (A → A, or B ⊆ A), **multi-valued dependency** (leads to 4NF).

### 5.9 Problems of data redundancy addressed by normalization (P1, P2, P6, P7 — 2 or 4 marks)

The four (P2 explicitly asks for "the four"), each with the mechanism and an example from the recurring `CourseNo` table:
1. **Insertion anomaly** — you cannot record one fact without inventing another. You cannot add a new course (CIS 500) until at least one student enrols in it, because `StudentName` is part of the primary key and cannot be NULL. Conversely, inserting a second row for John Warner risks typing a *different* address for him.
2. **Update anomaly** — a single real-world change must be applied to many rows. If John Warner moves house, his address appears in rows 1 and 5; updating only one leaves the database **inconsistent** (two addresses for one student).
3. **Deletion anomaly** — deleting one fact destroys another, unrelated fact. Deleting Alice Chalmers' enrolment (the only row for CIS 450) also erases the *existence* of the course CIS 450, its name and its credit value.
4. **Wasted storage / data inconsistency (redundancy itself)** — the same course name and credit value are stored once per enrolled student, consuming space and multiplying the opportunities for contradictory copies.

Normalization removes these by decomposing so that **each fact is stored exactly once, in the relation whose key it depends on**.

### 5.10 Database design phases (P3, P4, P6 — 2 to 5 marks)

- **Conceptual database design (2 marks):** the process of constructing a model of the data used by the enterprise that is **completely independent of any DBMS, physical storage or application program**. Deliverables: the entity types, their attributes and domains, the relationships with their multiplicity and participation constraints, candidate/primary keys, general integrity rules — usually expressed as an ER/EER diagram plus supporting documentation, and validated against the users' requirements and against redundancy.
- **Main basic components (P4, 5 marks):** entities; attributes (with domains); relationships (with degree); multiplicity/cardinality and participation constraints; keys (candidate, primary, alternate); plus any specialisation/generalisation hierarchies and enterprise constraints.
- **Logical database design (P6, 2 marks):** the process of mapping the conceptual model onto the **logical constructs of a particular data model** (here, the relational model) but **still independent of any specific DBMS product**. Activities: derive relations from entities and relationships, remove structures the relational model cannot handle (M:N relationships → bridge relations, multi-valued attributes → new relations), **validate by normalization to at least 3NF**, check against the transactions the users need, define referential-integrity actions, and review with the users.
- **Physical database design:** decides *how* the logical design is implemented in the target DBMS — base-table definitions with datatypes, file organisations, indexes, denormalisation for performance, storage estimates, security/user views.
- **Physical vs logical database designers (P4, 4 marks):** the **logical designer** identifies data, relationships and constraints and is concerned with *what* data is required and its structure, working DBMS-independently; the **physical designer** takes the finished logical model and decides *how* to realise it in a specific DBMS — mapping relations to base tables, choosing indexes and file organisations, designing security and estimating performance/space. The logical designer needs deep understanding of the organisation's data; the physical designer needs deep knowledge of the target DBMS's functionality.

### 5.11 DFD notations + Kabarak e-voting context diagram (P1, P2, P6, P7)

**The four notations (P6 asks for all four, 8 marks; P7 asks 2 marks each):**

| Component | Notation (Yourdon/DeMarco) | Meaning |
|---|---|---|
| **Process** | **circle/bubble** (or rounded rectangle in Gane–Sarson), labelled with a verb phrase and a number, e.g. `1.0 Validate Voter` | Work performed on data: transforms incoming data flows into outgoing ones. |
| **External entity (source/sink)** | **rectangle** (sometimes shadowed), labelled with a noun, e.g. `VOTER` | A person, organisation or system **outside** the boundary of the system that supplies data to it or receives data from it. |
| **Data flow** | **named arrow**, e.g. `→ vote cast` | Movement of data between processes, stores and external entities; the arrow shows direction. |
| **Data store** | **open-ended rectangle / two parallel lines**, labelled `D1 Voters register` | A repository where data is held for later use. |

**Context diagram (level-0) of the Kabarak University e-voting system (4 marks):** draw **exactly one** process bubble in the middle labelled **`0  Kabarak University E-Voting System`**, surrounded by external entities with labelled data flows crossing the system boundary, and **no data stores** (context diagrams show none):
```
   [ STUDENT / VOTER ] ──registration details, login credentials, vote──▶ ┌────────────────────┐
                       ◀──ballot, vote confirmation, results notice────── │        0           │
   [ CANDIDATE ]       ──nomination/manifesto details──────────────────▶  │  Kabarak Univ.     │
                       ◀──nomination status, tally────────────────────── │  E-VOTING SYSTEM   │
   [ ELECTORAL BOARD / ── election setup, candidate approval, open/close ▶│                    │
     RETURNING OFFICER]◀──audit log, final results report───────────────  └────────────────────┘
   [ REGISTRY / SIS ]  ──valid student register (eligibility)──────────▶
```
Marks come from: single numbered process, correct rectangle symbol for each external entity, every arrow **named**, arrows pointing both ways where appropriate, and no internal detail.

### 5.12 SQL sub-languages and functions (P5/P8 mainly)

**(a) Commands under each SQL sub-language (2 marks):**
- **DDL** (definition): `CREATE`, `ALTER`, `DROP`, `TRUNCATE`, `RENAME`, `COMMENT`.
- **DML** (manipulation): `INSERT`, `UPDATE`, `DELETE`, `SELECT` (some texts class SELECT as DQL), `MERGE`.
- **DCL** (control): `GRANT`, `REVOKE` (+ `DENY` in some products).
- **TCL** (transaction control): `COMMIT`, `ROLLBACK`, `SAVEPOINT`, `SET TRANSACTION`.

**(b) Single-row vs multiple-row functions (4 marks):** A **single-row (scalar) function** operates on **one row at a time and returns one value per row**, so the result set keeps the same number of rows — e.g. `UPPER(name)`, `LENGTH(name)`, `ROUND(cost,2)`, `CONCAT(Fname,' ',Lname)`, `SUBSTR()`, `SYSDATE`. A **multiple-row (aggregate/group) function** operates on a **whole set (group) of rows and returns a single value per group**, collapsing rows — e.g. `COUNT()`, `SUM()`, `AVG()`, `MAX()`, `MIN()`. Aggregates may be combined with `GROUP BY` to return one value per group and filtered with `HAVING`; scalar functions may appear anywhere in `SELECT`/`WHERE`, whereas aggregates may **not** appear in `WHERE`.

**(c) LENGTH() and AVG() with scripts (4 marks):**
```sql
-- LENGTH(): single-row; returns the number of characters in a string
SELECT StudentName, LENGTH(StudentName) AS NameLength FROM Students;
-- e.g. LENGTH('Faith Alum') = 10 (the space counts)

-- AVG(): multiple-row; returns the arithmetic mean of a numeric column, ignoring NULLs
SELECT AVG(FeeBalance) AS AverageBalance FROM Students;     -- = 10,545.00 on the printed data
SELECT Course, AVG(FeeBalance) FROM Students GROUP BY Course;
```
**(d) GROUP BY vs ORDER BY (4 marks):** `GROUP BY` **collapses** rows that share a value into one summary row per group, and exists to support aggregate functions — `SELECT Level, COUNT(*) FROM Module GROUP BY Level;` returns 3 rows from 7. `ORDER BY` **does not change the number of rows at all**; it only **sorts** the final result set, ASC (default) or DESC — `SELECT Name, Salary FROM SALESPERSON ORDER BY Salary ASC;`. `GROUP BY` is evaluated before `HAVING` and long before `ORDER BY`, which is always the last clause executed.

**(e) ROUND() vs TRUNC() (4 marks):** Both are single-row numeric functions taking (value, decimal places). `ROUND` applies **rounding to the nearest** value (0.5 and above rounds up, in magnitude); `TRUNC` simply **cuts off (truncates) the digits with no rounding**. `SELECT ROUND(45660.567,2), TRUNC(45660.567,2) FROM DUAL;` → `45660.57` and `45660.56`. `ROUND(3.7)=4` but `TRUNC(3.7)=3`; with a negative second argument both work to the left of the point: `ROUND(45660,-3)=46000`, `TRUNC(45660,-3)=45000`. (`TRUNC` is Oracle; MySQL's equivalent is `TRUNCATE(x,d)` — say which dialect you are using.)

**(f) LEFT JOIN vs RIGHT JOIN (4 marks):**
```sql
SELECT S.sname, C.cost FROM Suppliers S LEFT  JOIN Catalog C ON S.sid=C.sid;
SELECT S.sname, C.cost FROM Suppliers S RIGHT JOIN Catalog C ON S.sid=C.sid;
```
A `LEFT (OUTER) JOIN` returns **all rows from the left-hand table** plus matching rows from the right, putting **NULLs** in the right-hand columns where there is no match — so every supplier is listed, including those who have supplied nothing (cost NULL). A `RIGHT (OUTER) JOIN` returns **all rows from the right-hand table** plus matches from the left, with NULLs on the left where unmatched — so every catalogue entry is listed even if its supplier row is missing. The two are mirror images: `A LEFT JOIN B` ≡ `B RIGHT JOIN A`. An `INNER JOIN` returns only matched rows from both (which is why the P4 natural join in §4.12 returns nothing).

**(g) DELETE vs TRUNCATE (P4, 4 marks):**

| | `DELETE FROM t;` | `TRUNCATE TABLE t;` |
|---|---|---|
| Class | **DML** | **DDL** |
| WHERE clause | Yes — can delete selected rows | No — always removes **all** rows |
| Logging/speed | Row-by-row, fully logged, slower | Deallocates pages, minimally logged, much faster |
| Rollback | Can be rolled back (within a transaction) | Auto-commits; cannot normally be rolled back |
| Triggers | Fires DELETE triggers | Does not fire row triggers |
| Identity/counter | Retains the current AUTO_INCREMENT value | Resets the identity counter |
| Structure | Table, columns, constraints, indexes remain | Same — structure remains (unlike `DROP TABLE`, which removes the definition too) |
| FK-referenced table | Permitted (subject to FK rules) | Usually refused while a FK references the table |

**(h) Five commonly used constraints (P4, 5 marks):** `NOT NULL` (a value must always be supplied); `UNIQUE` (no two rows may share the value — enforces candidate keys); `PRIMARY KEY` (= UNIQUE + NOT NULL; enforces entity integrity, one per table); `FOREIGN KEY` (…REFERENCES parent(pk); enforces referential integrity, with ON DELETE/UPDATE actions); `CHECK` (a Boolean condition each row must satisfy, e.g. `CHECK (Age >= 18)`); (`DEFAULT` supplies a value when none is given).

**(i) Views (P4, P5, P8):** A **view** is a **virtual relation** whose definition is a stored `SELECT` query; it holds no data of its own, and is materialised each time it is referenced. *Five merits over base tables (P5/P8, 5 marks):*
1. **Security** — users can be granted access to a view exposing only permitted rows/columns (e.g. `Student_feebal_view` hides other courses), while the base table stays hidden.
2. **Reduced complexity / usability** — a multi-table join, aggregation or nested query is presented as one simple table, so end users write simple SELECTs.
3. **Logical data independence** — the view insulates programs from changes to the base tables; if the base table is restructured, the view can be redefined to present the old shape and applications need not change.
4. **Customised presentation** — different user groups get different names, derived columns, computed totals and orderings of the same data without duplicating it.
5. **Consistency and reuse of business logic** — a rule (e.g. "computer-science students") is written once in the view definition, so every user applies it identically; and **no extra storage** is consumed since only the definition is stored.
(Also acceptable: can enforce constraints via `WITH CHECK OPTION`. Limitations worth a line: views over joins/aggregates are often not updatable, and performance can suffer.)

**(j) Three schema objects in MySQL (P5/P8, 6 marks — 2 each):** **Tables** (base relations, the only objects that physically store rows, defined by columns with datatypes and constraints); **Views** (virtual, query-defined relations as above); **Indexes** (auxiliary access structures, typically B-tree, that speed up retrieval and enforce UNIQUE/PRIMARY KEY, at the cost of extra storage and slower writes). Other valid choices: **stored procedures/functions**, **triggers**, **sequences/AUTO_INCREMENT**, **users/privileges**.

### 5.13 Keys (P4, P5, P8, P6, P9)

- **Primary key (2 marks):** the candidate key chosen by the designer to be the **principal unique identifier** of tuples in a relation; its values are unique and never NULL (entity integrity). "`Emplno` is a PK" therefore means: no two employee rows may share an `Emplno`, `Emplno` may never be left empty, it is the value other relations reference, and the DBMS will normally index it.
- **Foreign key (2 marks):** an attribute (or set of attributes) in one relation whose values must **match the primary-key values of some (possibly the same) relation** — it is the mechanism that represents relationships between relations and is policed by referential integrity. Example: `Catalog.sid` → `Suppliers.sid`.
- **Distinguish PK from FK (4 marks):** a PK **identifies** rows within its own relation, must be unique and NOT NULL, and there is exactly one per relation; a FK **references** rows in another relation, **may be duplicated** (many orders per salesperson) and **may be NULL** (an unassigned employee), and a relation can have several FKs. A PK enforces entity integrity; a FK enforces referential integrity.
- **Candidate key (P6, 2 marks):** a minimal set of attributes that uniquely identifies each tuple — minimal meaning no attribute can be removed without losing uniqueness. A relation may have several.
- **Alternate key (P6, 2 marks):** any candidate key **not** chosen as the primary key (e.g. if `EmpID` is the PK, then a unique `NationalID` or `Email` is an alternate key); usually implemented with a `UNIQUE` constraint.
- **Relation schema (P6, 2 marks):** the **named structure/intension** of a relation — the relation name plus its list of attributes and their domains, e.g. `STUDENT(StudID: integer, Fname: varchar(30), Age: integer)`, together with its constraints. It is the *definition*; the set of tuples at a moment in time is the relation *instance/extension*.
- **Data model / relation / attribute / tuple (P5, P8, 4 marks — 1 each):** a **data model** is an integrated set of concepts for describing data, relationships between data and constraints on data (e.g. the relational, ER, object-oriented, hierarchical models); a **relation** is a named two-dimensional table of rows and columns holding data about one entity type; an **attribute** is a named column of a relation, drawn from a domain, representing one property of the entity; a **tuple** is a single row of a relation — one occurrence/instance of the entity, i.e. a set of related attribute values.
- **Strong vs weak entity (P9, 2 marks):** a **strong (regular) entity** exists independently and has **its own sufficient primary key** (e.g. `PATIENT`); a **weak entity** is **existence-dependent** on an owner entity and **cannot be identified by its own attributes alone** — its key is a *partial (discriminator)* key that must be combined with the owner's primary key (e.g. `PATIENT_HISTORY`, keyed by {PatientNo, VisitDate}, or `DEPENDENT` keyed by {EmpID, DependentName}). Drawn with a double rectangle and a double identifying-relationship diamond; deleting the owner deletes the weak entity.
- **Entity integrity vs referential integrity (P9, 2 marks):** see §5.3 — entity integrity constrains the **primary key within a relation** (unique, non-NULL); referential integrity constrains a **foreign key across relations** (must match an existing PK value or be wholly NULL).

### 5.14 Transactions (P4, P9)

- **Transaction (1 mark):** a **logical unit of work** on the database — one or more SQL operations that must be executed **entirely or not at all**, taking the database from one consistent state to another (e.g. debit one account and credit another).
- **ACID properties (P4, 4 marks — 1 each):**
  - **Atomicity** — "all or nothing": every operation in the transaction completes, or the whole transaction is undone; there is no partial effect.
  - **Consistency** — a transaction transforms the database from one consistent state (all integrity constraints satisfied) to another consistent state.
  - **Isolation** — concurrently executing transactions do not see each other's intermediate, uncommitted results; each behaves as if it were running alone (enforced by locking or multiversioning).
  - **Durability** — once a transaction has **committed**, its effects are permanent and survive any subsequent system failure (guaranteed by the write-ahead log and forced writes).
- **Commit (1 mark):** the statement/operation that **successfully ends a transaction**, making all its changes permanent and visible to other transactions, and releasing its locks.
- **Rollback:** the operation that **aborts** a transaction and uses the log to undo all of its changes, returning the database to the state at the start of the transaction (or at a `SAVEPOINT`).
- **COMMIT vs ROLLBACK (P9, 2 marks):** COMMIT makes the work **permanent and public** and cannot be reversed; ROLLBACK **discards** the work and restores the prior state. Both terminate the transaction and release locks; DDL usually forces an implicit COMMIT.
- **Isolation (1 mark):** as above — the property that a transaction's partial results are invisible to other concurrent transactions; controlled by isolation levels (READ UNCOMMITTED → SERIALIZABLE), trading concurrency against the anomalies lost update, dirty read, non-repeatable read and phantom read.
- **Serializability (1 mark):** a schedule of interleaved concurrent transactions is **serializable** if it produces exactly the same final database state as *some* serial (one-after-another) execution of those same transactions; serializability is the correctness criterion that concurrency-control protocols (e.g. two-phase locking) aim to guarantee.
- **Lock (1 mark):** a control variable the DBMS associates with a data item to **restrict concurrent access** to it — a *shared (read)* lock permits other readers but no writers, an *exclusive (write)* lock permits no other access; locks are acquired before access and (under 2PL) released only at commit.
- **Three basic structures of SQL queries (P4, 3 marks):** `SELECT` (the projection — which columns/expressions to return), `FROM` (the source relations, and how they are joined), `WHERE` (the restriction — the predicate rows must satisfy); with `GROUP BY`/`HAVING`/`ORDER BY` as the optional extensions.

### 5.15 Database security (P4, P9)

- **Threats and their impacts (P9, 3 marks):** a threat is any situation or event, intentional or accidental, that may adversely affect a system. Impacts: **loss of confidentiality** (unauthorised disclosure of data — e.g. exam marks or salaries leaked — causing loss of trust, legal/regulatory penalties); **loss of integrity** (data altered or corrupted, so decisions are made on wrong information, and the errors propagate through reports); **loss of availability** (data or system inaccessible — downtime halts operations, revenue and service delivery); plus **loss of privacy** for individuals and **financial/reputational loss** and possible theft or fraud.
- **Computer-based controls (P4, 6 marks) / five ways of achieving protection (P9, 5 marks):**
  1. **Authorisation and access control** — identify and authenticate every user (user IDs, strong passwords, MFA) and grant only the privileges needed, using `GRANT`/`REVOKE` and roles (principle of least privilege).
  2. **Views** — restrict each user to a virtual relation containing only the rows and columns they may see, hiding the base tables.
  3. **Backup and recovery** — periodic backups plus journaling/write-ahead logging, so a consistent state can be restored after media or system failure (with checkpointing and rollforward/rollback).
  4. **Integrity constraints** — PK/FK/CHECK/NOT NULL and business rules, so invalid data cannot enter and corrupt the database.
  5. **Encryption** — encode data at rest and in transit so that intercepted or stolen data (e.g. the SHA-hashed passwords in the `users` table) is unusable without the key.
  6. **Auditing / audit trails** — log who accessed or changed what and when, to deter and detect misuse.
  7. **RAID / redundant hardware** — protect availability against disk failure.
  8. **Physical security and personnel procedures** — locked server rooms, screened staff, separation of duties, and secure disposal of media.

### 5.16 Object-oriented data modelling — 3 benefits + 3 weaknesses (P9, 6 marks)

**Benefits vs the relational model:** (1) **Richer semantics / natural modelling** — objects encapsulate both state and behaviour (methods) and support complex, nested and user-defined types, so complex real-world objects (multimedia, CAD, spatial data) are represented directly instead of being scattered over many normalised tables; (2) **No impedance mismatch** — the database's objects map one-to-one onto the objects of the OO programming language, eliminating the conversion code and the constant join/flatten cycle, which also improves navigation performance for object graphs; (3) **Inheritance and reuse** — classes, subclasses, polymorphism and encapsulation allow definitions to be reused and extended, and object identity (OID) gives each object a permanent, system-generated identity independent of its attribute values.

**Weaknesses:** (1) **No universally accepted, mathematically grounded standard** — there is nothing equivalent to the relational algebra/calculus or to SQL's standardisation, so products are proprietary and skills/portability suffer; (2) **Weaker ad-hoc query and optimisation support** — declarative querying and set-at-a-time optimisation are far less mature than in relational systems, and navigating by OIDs is procedural; (3) **Maturity, cost and skills** — relational DBMSs have decades of tuning, tooling, concurrency-control, security and recovery support, plus a huge trained workforce and installed base; OO systems are less mature, harder to administer, have a steeper learning curve and pose a bigger migration risk. (Also acceptable: encapsulation conflicts with ad-hoc access; schema evolution is harder.)

### 5.17 Miscellaneous single-appearance items (learn the one-liners)

- **Types of information systems (P1, P2, 2 marks):** any two of — Transaction Processing Systems (TPS), Management Information Systems (MIS), Decision Support Systems (DSS), Executive Information Systems (EIS), Expert/Knowledge-based systems, Office Automation Systems.
- **Business information generated by application programs (P1, P2, 2 marks):** *one type, with an example* — e.g. **transaction/operational information**: a sales order-processing program produces invoices and daily sales listings used to bill customers and dispatch stock; or **management summary information**: a payroll/HR program produces a monthly departmental salary-cost report that management uses to control the wage bill; or **exception reports**: a stock program lists items below re-order level so purchasing can act.
- **Characteristics/features of the database approach (P4, P5, P8):** self-describing nature (a **system catalogue/data dictionary** holds the metadata); **insulation of programs from data** (program–data independence); **controlled redundancy** through a single shared repository; **support for multiple views** of the same data; **sharing of data with multi-user concurrency control**; **centralised security, authorisation, backup and recovery**; **integrity constraint enforcement**; **ad-hoc query facility (SQL)**; support for transactions (ACID).
- **Relational data model with example diagram (P6, 4 marks):** the data model in which all data is represented as a **collection of named relations (two-dimensional tables) of rows (tuples) and columns (attributes)**, where each cell holds a single atomic value, rows are unordered and unique, and **relationships are represented purely by shared data values (foreign keys)** rather than by pointers. Draw two labelled tables — e.g. `DEPARTMENT(DeptID PK, DName)` and `EMPLOYEE(EmpID PK, Fname, DeptID FK)` — with an arrow from `EMPLOYEE.DeptID` to `DEPARTMENT.DeptID`, and mark degree (number of columns) and cardinality (number of rows).
- **Participant / entity instance (P3, 2 marks each):** a **participant** is an entity type that takes part in a given relationship (a binary relationship has two participants, each with a role and a multiplicity). An **entity instance (occurrence)** is one particular, uniquely identifiable member of an entity type — e.g. the entity type `STUDENT` has the instance "Jenny Lin, 185 Winder Circle".
- **Bank accounts specialisation (P5/P8 Q4c, 5 + 5 marks):** draw the **superclass `ACCOUNT(Account_No PK, Date_Opened, Balance, Account_type)`** with a specialisation triangle/circle to the **subclasses `CHECKING(Service_Charge)`, `SAVINGS(Interest_Rate)`, `LOAN(Interest_Rate, Payment)`**; because "the account can be only one of its subclasses", mark the specialisation **disjoint (d)** and, since every account is one of the three, **total** — label it as defined by the attribute `Account_type` (attribute-defined specialisation). The **schema diagram** then shows the tables `ACCOUNT(Account_No, Date_Opened, Balance, Account_type)`, `CHECKING(Account_No FK→ACCOUNT, Service_Charge)`, `SAVINGS(Account_No FK, Interest_Rate)`, `LOAN(Account_No FK, Interest_Rate, Payment)`, each subclass keyed by the inherited `Account_No`, with arrows drawn from each FK to `ACCOUNT.Account_No`.
- **Characteristics of a table violating 1NF and how to convert it (P9 Q5a, 5 marks):** *Characteristics* — one or more cells contain **multiple values (a multi-valued attribute) or a repeating group** of related fields; the table has "nested" structure, no single atomic value per row-column intersection; often no proper primary key can identify a single fact; column meaning may depend on position within a list. *Conversion* — (i) identify the repeating group; (ii) either **flatten it**, creating a separate row for each value of the repeating group and duplicating the non-repeating (key) data, then choose a composite primary key that includes the repeating attribute; **or** (iii) preferably **remove the repeating group into a new relation** together with a copy of the original relation's primary key, which becomes a foreign key, and give the new relation the composite key {original PK, repeating attribute}. Illustrate with the P6 `Courses`/`Grades` example in §4.3.

---

## 6. Figure-dependent questions — you MUST open the original files

Text extraction captured all wording, ASCII tables and typed relation schemas, but **every embedded image was lost**. The following recurring or high-mark items cannot be fully answered from the text alone. I have not guessed at their content.

| Paper & item | Marks | What is missing |
|---|---|---|
| **P7 Q1(a)–(d)** — Alice's DVD-lending E-R diagram | 3 + 3 + 2 + 4 = **12 marks of the compulsory question** | The diagram itself. You are asked to name Entity **E1**, Key **K1**, Attributes **A1, A2**; Entity **E2**, Key **K2**, Attribute **A5**, multi-valued Attribute **A6**; to name the notation used; and to write the relation schemas for E1 and E2. From the *scenario text* you can reason that the two entities are almost certainly **FRIEND** (key `FID`, attributes `Name`, `Telephone` — telephone is described as "numbers", plural, so it is the multi-valued one) and **DVD** (key `DVDID`, attributes `Star actor name`, `Title`), with a `BORROWS` relationship carrying `DateBorrowed`/`DateReturned` — **but which label sits on which slot (A1 vs A2, A5 vs A6) can only be read off the picture.** Open the file. |
| **P9 Q1(c)** — "Interpret the following entity relationship diagram" | 4 | The ERD. Practise the *skill*: read off entity names, keys, relationship name, degree, cardinality (1:1/1:N/M:N) and participation (mandatory/optional), then state each in a sentence of the form "Each X *verb* at least/at most N Y". |
| **P9 Q1(e)** — Match/players ER fragment → complete the SQL statement; explain `season_score`; insert four rows | 4 + 1 + 4 = **9** | The fragment. §4.14 gives a defensible template and the `season_score` answer, but the actual attribute list and the constraint being maintained are in the image. |
| **P9 Q3(a)** — "Employees Details" query extract | 5 + 3 + 4 + 3 + 5 = **20 (a whole Section B question)** | The result-set image: exact column names, datatypes, and the row for Regina Kimberly / KIMATHI. §4.13 gives the templates; you need the image for exact column names. |
| **P9 Q5(b)** — "Examine the table shown below": why not 2NF, normalise to 3NF, identify primary/alternate/foreign keys | 2 + 10 + 3 = **15** | The table. This is a **15-mark normalization question whose data is entirely in an image.** Use the method drilled in §4.1–§4.3, but you cannot rehearse the actual answer without the file. |
| **P5 / P8 header `[pic]`** | 0 | Only the university logo — nothing lost. |
| **P4 tables** | — | Intact (ASCII art): Customers, Persons, Items, Staffs all readable. |
| **All "draw an ERD / draw the notations / draw the context diagram" items** (P1, P2, P3, P6, P7, P9 — 4–12 marks each) | many | Nothing is missing from the *question*, but these are **hand-drawing answers**: you cannot revise them by reading. Draw each of the four recurring scenarios (university/departments, college/classes/rooms, hospital patient/history, Suppliers-Parts-Catalog) from memory in Chen, crow's-foot **and** UML notation. |

**Action item:** before Week 9, open **P7 and P9** in Word/PDF and copy the four missing figures onto one A4 sheet (Alice's ERD, P9's ERD, P9's Match fragment, P9's Employees Details extract and Q5 table). P9 is the most recent paper and therefore the most likely template for a 2026 retake — its two image-based questions are worth up to 35 marks and you are currently blind to them.

---

## 7. Week-by-week study plan

**Today: 4 August 2026 → retake: mid-October 2026 ≈ 10 weeks.** Sequenced by dependency: concepts → ER modelling → relational mapping → normalization → SQL → peripheral topics → timed practice. Weighting follows §3.

**Week 1 (4–10 Aug) — Foundations & the database environment**
Definitions: data, database, DBMS, data model, relation, attribute, tuple, schema vs instance (§5.13). File-based approach: draw the diagram, learn six limitations, and write out program–data dependence vs independence until it flows (§5.5). Characteristics/features of the database approach (§5.17). Types of information systems and business information (§5.17).
*Target: P1 Q1(c), P2 Q1(a–d), P3 Q1(b–d), P4 Q1(a), P5/P8 Q1(a,b).*

**Week 2 (11–17 Aug) — Three-level architecture & data independence**
ANSI-SPARC diagram drawn from memory, all three levels explained at 2 marks each, logical vs physical data independence, three-tier client/server architecture, client–server justification (§5.4). Conceptual / logical / physical design phases and the logical-vs-physical designer distinction (§5.10).
*This is a Guaranteed 6-mark block in the compulsory question in 6/9 papers — over-learn it.*

**Week 3 (18–24 Aug) — ER modelling: the vocabulary**
Entity, attribute, key, composite, multi-valued, derived — **symbol + definition + example** in Chen notation (§5.1). Strong vs weak entity. Participant, degree, entity instance. Unary/recursive relationships with a drawn example (§5.7). Cardinality, existence/optionality, degree; cardinality ratios 1:1, 1:N, M:1, M:N (§5.6). Practise the **three notations side by side** (Chen diamonds, crow's-foot, UML min..max) on one small example, because the papers switch notation between sittings without warning.

**Week 4 (25–31 Aug) — ER modelling: the four recurring scenarios**
Draw each, from the printed wording, three times each, in the notation each paper requests:
1. University → departments → courses → modules → lecturers → students (crow's-foot; P1, P2, P3, P7).
2. College → classes → teachers → rooms (UML in P1/P2, crow's-feet in P6/P7).
3. Hospital patient → patient history, three example attributes (UML; P1, P2, P3, P7, P9) — note this is a **weak-entity** case.
4. Suppliers / Parts / Catalog (Chen, with multiplicities and `cost` on the relationship diamond; §4.4).
Then P9 Q4's four mini-scenarios (employees/projects, course prerequisites — a recursive M:N, course sections, patient history) and P9 Q4b's lecturer/module/lecture/student diagram, plus P3's researchers scenario and P5/P8's bank specialisation/EER (§5.17).

**Week 5 (1–7 Sep) — Relational mapping, keys and integrity**
Relational data model and its properties (§5.17). Candidate / primary / alternate / foreign keys, and PK vs FK (§5.13). Entity, referential, domain and enterprise integrity constraints with mechanisms (§5.3). How M:N relationships and multi-valued attributes become bridge relations. Properties of a normalized relation (§5.2).

**Week 6 (8–14 Sep) — Normalization (the highest-value single skill)**
Functional dependency: full, partial, transitive (§5.8). 1NF, 2NF, 3NF definitions and the anomalies each removes (§5.9). Then **work all four tables by hand, twice**: the `CourseNo` table (§4.1 — memorise the three output relations), P4's `Staffs` table including the duplicate-tuple flag (§4.2), P6's `RegNo/Courses/Grades` un-normalized table (§4.3), and P9 Q5's 1NF-violation theory (§5.17). Finish by writing the "identify primary, alternate and foreign keys in your 3NF relations" step for each — P9 awards 3 marks for exactly that.

**Week 7 (15–21 Sep) — SQL part 1: DDL and the recurring schemas**
`CREATE DATABASE` / `CREATE TABLE` with datatypes, PK, FK, NOT NULL, UNIQUE, CHECK, DEFAULT (§5.12h); `ALTER TABLE` ADD column / RENAME column / ADD PRIMARY KEY / ADD FOREIGN KEY; `DROP TABLE`; `TRUNCATE` vs `DELETE`. Write out from memory, timed: SALESPERSON+ORDERS (§4.5), Suppliers/Parts/Catalog with keys (§4.4a), EMPLOYEE and STUDENT (§4.7), Library BOOK/PUBLISHER in the right parent-first order (§4.7), P9's `teams` table from the field spec (§4.7), the `users` table with the SHA-length justification (§4.10).

**Week 8 (22–28 Sep) — SQL part 2: DML, functions, joins, views**
`SELECT`/`WHERE`/`AND`/`IN`/`BETWEEN`(inclusive-endpoint trap)/`LIKE`(wildcards + collation)/`IS NULL`/`DISTINCT`/`ORDER BY`; aggregates `COUNT/SUM/AVG/MAX/MIN` with `GROUP BY … HAVING`; subqueries (`IN`, `NOT IN`, `NOT EXISTS`) and the anti-join; `INSERT`, `UPDATE` (including `Salary*1.05`), `DELETE`; inner/natural/LEFT/RIGHT joins; `CREATE VIEW` + five merits. Drill by producing the **result sets**, not just the queries: the `Module` LIKE '%S' answer (5 rows, including "Intro to Business"), the level counts 4/1/2, `AVG(FeeBalance)=10,545.00`, the DISTINCT-salary two-row table, the 5% increment values 47,943 / 56,700 / 36,645, and the **empty** P4 natural join with its explanation.

**Week 9 (29 Sep – 5 Oct) — Peripheral high-mark topics + the figure gap**
DFD symbols and the Kabarak e-voting context diagram (§5.11). Transactions and ACID, COMMIT/ROLLBACK, isolation, serializability, locks (§5.14). Database security: threats, impacts, computer-based controls, five protection methods (§5.15). Object-oriented modelling benefits/weaknesses (§5.16). MySQL schema objects. **Then execute the §6 action item:** open P7 and P9, copy the five missing figures onto one sheet, and answer P7 Q1 and P9 Q1(c),(e), Q3 and Q5 properly with the images in front of you.

**Week 10 (6–12 Oct) — Timed practice and targeted repair**
- **Day 1:** sit **P9 (Aug 2024)** under strict 2-hour conditions, closed book — it is the newest paper and the likeliest template. Mark against §4/§5/§6.
- **Day 3:** sit **P6 (Apr 2023)** or **P7 (Aug 2022)** — whichever lineage your unit code matches — again timed. These two cover the full L-A archetype set.
- **Day 5:** sit **P5 or P8 (2022 Fundamentals)** if your code is COMP 121/BBIT 121/INTE 121, otherwise **P3 (Apr 2021)**.
- **Days 6–7:** repair only what you dropped marks on. Do not re-read what you already score full marks on. Final-morning skim list: the three-level architecture diagram, the `CourseNo` 2NF decomposition, the Suppliers/Parts/Catalog query set, the two integrity constraints, and the four ER scenarios.

**Standing rules for the exam room**
1. In Section A, answer the SQL block last — the definitions and diagrams are faster marks per minute.
2. In Section B, read all four questions and pick the two containing the archetypes you have drilled (there will always be at least one normalization question and at least one SQL question).
3. Whenever the printed data is impossible, mislabelled or missing (the P4 duplicate staff row, the P4 disjoint natural join, the P6 "students" in an EMPLOYEE question, the P5/P8 "Compute Science" spelling, the BETWEEN endpoints, the P9 missing figures) — **write one sentence naming the problem and stating your assumption, then answer.** Every one of those sentences is a method mark that a silently-wrong answer forfeits.