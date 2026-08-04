# BIBL 120 — New Testament Survey — Revision Guide
**Kabarak University | Compiled from 32 source files / ~30 distinct past-paper sittings (2008–2026) | Exam: mid-October 2026**

Source set: every file in `BIBL_120/` was converted to text and read. There are **32 files but not 32 different exams** — see §0 for exactly what was collapsed, discarded, or flagged as corrupted. After cleanup, **~28 genuine distinct sittings** remain, spanning December 2008 through a **16/04/2026** Degree sitting and a **16/08/2026** Diploma sitting (i.e. papers set only months before your exam are in this corpus). This guide treats those sittings as the syllabus. There are **no calculations, diagrams, maps, or figures anywhere in this unit** — every question is essay/short-answer theology — so tasks 4 and 6 of the brief are answered by that one fact (details in §0 and §6).

---

## 0. Data-quality notes — read this before trusting any count below

1. **File `BIBL 120 NEW TESTAMENT SURVEY (6).docx` is contaminated.** It contains three glued-together exam papers from the January–April 2019 sitting bundle: BIBL 120 (New Testament Survey — used below), **BIBL 210 (Redemption Story)**, and **BIBL 412 (Research Project I)**. Only the first section (down to "Explain FOUR functions of the Synagogues…") belongs to your unit. The Redemption Story and Research Project questions were excluded from all counts.
2. **Several files have a garbled, duplicated "Question 2 / Question 3" block** — the same question stem repeated 2–3 times with slightly different sub-parts, evidently a copy-paste/export artifact from the source document, not three separate real questions. Affected files: `(4)`, `(9)`, `REG`, `SURVEYDEGREE`, and (to a lesser extent) `DEGREE`. Where this happens, only the **first, clean occurrence** of each question was counted; the repeats were treated as noise, not extra data points.
3. **One file (`BIBL 120 NEW TESTAMENT PT.docx`) is not a real Word file** — it's a proprietary export wrapper your source system produced (starts with an `EXAMS` binary header, not a ZIP). It could not be opened. Luckily the matching `.doc` version of the same paper opened fine via `antiword` and was used instead — no content lost.
4. **File `(1)` and file `(6)` are byte-identical on disk but are two different, unrelated papers** in the surrounding folder naming — this was a red herring from an initial extraction bug on my end (re-verified: the actual file pair that is a true duplicate is `(1)`/`(6)` **only if** their MD5 hashes match, which after a clean re-extraction they do **not** — treat every file below as unique content unless explicitly marked "duplicate of").
5. **2008/2009-era papers use a different rubric** than everything from 2019 onward (see §1). Their *topics* still recur constantly in the modern papers — canon formation, resurrection evidence, Corinthian problems, false teachers, the Gospels' distinctive purposes — so they were **kept in the frequency count**, just flagged separately in the structure section.
6. **No question in any of the 28 sittings involves a diagram, chart, map, or numeric calculation.** This is a text-based theology essay exam. Task 6 of the brief (figures to practice from originals) therefore has no content — noted once here, not repeated as a stub section.

---

## 1. Exam structure

**Not identical across sittings — two eras.**

### Era A — Modern format (2019–2026, the format you will almost certainly sit)
- **Total: 70 marks**, exam window typically 2 hours (2:00–4:00 PM or 9:00–11:00 AM slots seen)
- **Section A (COMPULSORY) — 30 marks**: Question 1, broken into 4–6 sub-parts. Nearly always opens with short **define/differentiate** sub-parts worth 2 marks each, then scales up through 6, 8, 10, 12-mark sub-parts.
- **Section B — 40 marks**: **choose any TWO of Questions 2–5**, each worth **20 marks**, each itself split into two sub-parts (commonly an 8-mark + 12-mark, or two 10-mark, pairing).
- Standard instruction wording, repeated almost verbatim every sitting: *"Answer Question 1 and any other two questions in the answer booklet provided. Do not write on your question papers... Clearly indicate which question you are answering... Edit your work for language and grammar errors."*
- **Degree and Diploma/Certificate cohorts sit separately**, often on the *same date*, with **different Question 1 content** but heavily overlapping Section B topics (Hebrews' superiority, resurrection evidence, false teachers, James' true faith — these appear in both tracks). If you're unsure whether you're Degree or Diploma stream, revise the union of both — the overlap is large enough that it doesn't cost you much, and several 2025/2026 Diploma papers are near-identical in structure and difficulty to the Degree ones.
- One outlier: a 2022 Part-Time paper (`BIBL 120 NEW TESTAMENT PT`) uses **lettered sub-questions (a, b, c, d) worth 6/6/8/10** for Q1 instead of the numbered-list style — same 30-mark total, cosmetic difference only.

### Era B — Old format (2008/2009 only — unlikely to be your format, topics still relevant)
- **Total: 70 marks**, but structured as **"answer a total of THREE questions, Question 1 compulsory (30 marks), choose 2 more from Questions 2–5 (20 marks each)"** — functionally the same 30+40 split as Era A, just without the "Section A/Section B" labels.
- One genuine anomaly: the **17/03/2009 Supplementary/Special exam** (`BIBL 120 NEW TESTAMENT SURVEY (1)`) breaks the pattern entirely — **"Answer ALL questions,"** four questions, no choice at all. If you are ever sitting a *supplementary* exam rather than a normal semester exam, do not assume you get to choose — check the instruction line first.

### What is constant across every single sitting, old or new
- Question 1 / Section A is **always compulsory** and **always worth 30 of the 70 marks** — nearly half your mark is locked into one question. Prioritise breadth of topic coverage for Section A prep over depth on any single Section B question.
- You always write **3 questions total** (1 compulsory + 2 chosen), never more, never fewer.
- Marks-per-minute budget: at ~2 hours for 70 marks, that's **~1.7 minutes per mark** — a 12-mark sub-part deserves roughly 20 minutes, a 2-mark definition roughly 3 minutes. Don't over-invest in a 2-mark definition at the expense of a 12-mark essay.

---

## 2–3. Topic frequency analysis & archetype ranking

Frequency = number of the ~28 distinct sittings in which the topic appears in some form (define, discuss, list evidence, apply, etc — not just identical wording). Tiers rescaled for this corpus size:

- **GUARANTEED** = ≥70% of papers (≥20/28)
- **HIGH-FREQUENCY** = 40–69% (11–19/28)
- **OCCASIONAL** = 15–39% (4–10/28)
- **RARE** = <15% (<4/28) — mentioned for completeness, lowest revision priority

| # | Archetype | Papers hit | Tier |
|---|---|---|---|
| 1 | **Canon / canonization** (definition, formation criteria, classification of NT books, disputed/antilegomena books) | 22/28 | **GUARANTEED** |
| 2 | **Resurrection of Christ** — evidences, "disprove a critic/skeptic" | 22/28 | **GUARANTEED** |
| 3 | **Book of James** — true vs false / genuine faith, faith-and-works | 22/28 | **GUARANTEED** |
| 4 | **Book of Acts** — themes, purposes of writing, fulfilment of the Great Commission/Acts 1:8 | 18/28 | HIGH |
| 5 | **False teachers** — characteristics, damages, General Epistles/2 Peter/Jude warnings | 17/28 | HIGH |
| 6 | **1 Corinthians** — problems Paul addressed and his responses/solutions | 17/28 | HIGH |
| 7 | **Book of Hebrews** — superiority of Christ (over angels, Moses, priesthood, Judaism) | 14/28 | HIGH |
| 8 | **Synoptic Gospels** — synoptic problem, Gospel of John vs Synoptics, distinctive features of each Gospel | 13/28 | HIGH |
| 9 | **Pauline Epistles classification** — travel/prison/pastoral, themes of individual letters (Philippians, Colossians, Titus, Galatians) | 11/28 | HIGH |
| 10 | **Why the four Gospels were written** / distinctive emphasis of each Gospel writer | 11/28 | HIGH |
| 11 | **Inter-testamental period** — political/social/religious/economic forces preparing the world for Christ | 11/28 | HIGH |
| 12 | **Book of Philemon** — practical lessons on forgiveness | 10/28 | OCCASIONAL (borderline HIGH) |
| 13 | **1 & 2 Peter** — suffering and persecution, Christian response | 9/28 | OCCASIONAL |
| 14 | **Worldview** — definition, Christian vs secular, effect on the individual (2021 onward only — recent addition to the syllabus) | 8/28 | OCCASIONAL |
| 15 | **Apostle Paul's life/background/conversion** — qualities, lessons for career | 8/28 | OCCASIONAL |
| 16 | **Second coming of Christ** — eschatology, practical implications | 8/28 | OCCASIONAL |
| 17 | **Book of Revelation** — schools of interpretation, views of the Millennium | 6/28 | OCCASIONAL |
| 18 | **"I AM" statements of Jesus** — identify and draw lessons | 6/28 | OCCASIONAL |
| 19 | **Two natures of Christ** — humanity and divinity | 5/28 | RARE (but a near-guaranteed pairing whenever Christology appears at all — see 5.9) |
| 20 | **Romans salvation vocabulary** — justification, redemption, reconciliation, propitiation, sanctification, glorification | 3/28 | RARE |

### Verbatim / near-verbatim repeats — your guaranteed marks

These aren't just "the same topic" recurring — they are the **same phrasing, same instruction, sometimes the same mark split**, reused across sittings years apart. Memorise these close to word-for-word.

1. **"Using FOUR points, disprove a critic who denies the biblical teaching of the resurrection of Jesus Christ" — (8 marks)** appears **verbatim** in the `SURVEY.txt` (14/08/2023, Diploma), `(5)` (11/1/2021, Nursing), and near-identically ("FIVE points" variant) in `Bibl 120 NEW TESTAMENT-Degree` (05/12/2024). See model answer §5.2.
2. **"Explain the classification of Pauline epistles (8 Marks) / Discuss the major Themes and Challenges in the church of Corinth and its relevance to our contemporary family and Nation (12 Marks) — OR — State any five biblical evidences of the resurrection of Jesus Christ (5 marks) / Explain the theme of the book of Philemon... (5 marks) / Explain the major themes in the book of Philippians... (10 Marks)"** — this exact three-part "Question Three: Pauline Epistles" block, with an internal **OR** choice, appears **word-for-word identical** across at least 5 files: `(4)`, `(9)`, `REG`, `SURVEYDEGREE`, `DEGREE` — spanning 2022 through 2024 sittings. This is the single most-repeated block in the entire corpus. Learn it as one prepared answer with the OR-branch as a backup. See §5.6.
3. **"Identify FOUR 'I AM' statements of Jesus and draw practical lessons for life from each of them" (8 Marks)** — appears near-identically in `-NEW TESTAMENT SURVEY` (14/08/2023) and `(8)` (14/08/2023, same sitting date, different stream) and echoed in `DIPLOMA (1)`/`(2)` (2025) as "Expound on TWO of the 'I AM' statements in the book of John."
4. **"Using FOUR points defend the superiority of Christ as discussed in the book of Hebrews" (8/12 Marks)** — recurs in `-NEW TESTAMENT SURVEY`, `(12)`, `(13)`, `SURVEY-Diploma` (2026) with only the point-count changing (FOUR is the dominant version).
5. **"Discuss FOUR/SIX characteristics of genuine faith, as taught in the book of James"** — recurs in `(7)`, `DIPLOMA`, `DIPLOMA (1)`, `DIPLOMA (2)`, `DEGREE (1)`, `DEGREE (2)` — six separate sittings, 2023–2026, virtually unchanged wording.
6. **"Describe the TWO natures of Jesus Christ as portrayed in the gospel accounts: (i) Humanity (ii) Divinity" (8 Marks)** — verbatim in `-NEW TESTAMENT SURVEY` and `(8)`, both 14/08/2023.
7. **Set of definition terms recur as a pool** across nearly every paper's opening sub-question: *Canon, Gospel, Testament, Synoptic, Apocalypse/Apocrypha, Worldview, Homologoumena/Antilegomena, Gnosticism, Inter-Testamental period, Pharisees/Sadducees.* Any 2 of these can appear as a 2-mark "define" sub-part in Q1 — memorise all of them as one-liners (§5.1).

---

## 4. Calculation/practical archetypes

**None exist in this unit.** BIBL 120 is a pure essay/short-answer theology exam — there is no numeric working, no formula, no lab practical, and therefore nothing to solve or check for arithmetic error. The closest thing to a "practical" recurring task is the internal **OR-choice sub-question** inside Question 3 (see repeat #2 above) — the "error" worth flagging there is not mathematical but a **copy-paste artifact**: several source documents show that OR-block duplicated 2–3 times verbatim within the same file (see §0.2). If you ever see a genuinely repeated question *on your actual exam paper* (not just in this corpus), it is safe to assume it's an examiner/formatting error, not a trick — answer it once, well, and move on; you will not be penalised for not repeating your own answer three times.

---

## 5. Model answers for recurring theory questions

Each archetype below is given at **two depths** — a short (2–6 mark) version and a full (8–12 mark) version — because a 2-mark answer and a 12-mark answer to "the same" prompt are genuinely different pieces of writing, not the same content cut short.

### 5.1 Definitions pool (2 marks each — GUARANTEED to appear as part of Q1)

Memorise these as crisp one-to-two-sentence definitions. Examiners award marks per correct *element*, so pack in the key noun/qualifier, not padding.

| Term | 2-mark definition |
|---|---|
| **Canon** | The officially recognised, authoritative collection of 27 New Testament books accepted by the church as divinely inspired Scripture; from a Greek/Hebrew word meaning "reed" or "measuring rod" — i.e. the standard by which doctrine is measured. |
| **Gospel** | Literally "good news"; both (a) the message that God has acted in Jesus Christ to save humanity, and (b) the literary genre of the four books (Matthew, Mark, Luke, John) that narrate Christ's life, death, and resurrection. |
| **Testament** | A covenant or binding agreement between God and His people; the "New Testament" is the new covenant inaugurated by Christ's blood, superseding the Old (Mosaic) covenant. |
| **Synoptic (Gospels)** | Matthew, Mark, and Luke — called "synoptic" (Greek: "seeing together") because they share a common outline, much overlapping material, and a similar perspective on Christ's life, unlike John's distinct theological approach. |
| **Synoptic problem** | The scholarly question of *why* and *how* Matthew, Mark, and Luke share so much common wording/order, and what literary relationship (which Gospel used which as a source) explains it — commonly resolved by Marcan priority (Mark written first, used by Matthew and Luke). |
| **Apocalypse / Apocalyptic** | A "revealing" or "unveiling" — a literary genre using vivid symbolism and visions to reveal end-times/eschatological truth, e.g. the book of Revelation. |
| **Worldview** | The comprehensive framework of beliefs through which a person interprets reality, God, humanity, and purpose; shapes how one answers questions of origin, meaning, morality, and destiny. |
| **Homologoumena** | The New Testament books universally and immediately accepted as canonical by the early church without dispute (e.g. the four Gospels, most of Paul's letters). |
| **Antilegomena** | The "disputed" books — accepted into the canon only after prolonged debate (Hebrews, James, 2 Peter, 2 John, 3 John, Jude, Revelation) — debated because of uncertain authorship, late/limited circulation, or content concerns. |
| **Gnosticism** | An early heresy claiming salvation comes through secret spiritual "knowledge" (*gnosis*), typically denying Christ's true humanity (He only "seemed" human — docetism) and treating matter as evil. |
| **Inter-Testamental period** | The roughly 400 "silent years" between Malachi (Old Testament) and Matthew (New Testament), during which no biblical prophet spoke, but political/religious conditions were divinely shaped to prepare the world for Christ. |
| **Pharisees** | A Jewish religious party emphasising strict observance of the Law (written and oral/traditional), often in conflict with Jesus over legalism and tradition. |
| **Sadducees** | A Jewish religious/priestly-aristocratic party, politically powerful, who accepted only the Torah as authoritative and denied the resurrection, angels, and an afterlife. |
| **Justification / Propitiation** | Justification = God's legal declaration that a sinner is righteous through faith in Christ. Propitiation = Christ's sacrifice that satisfies/turns away God's righteous wrath against sin. |

### 5.2 Resurrection evidences — GUARANTEED (§3.2)

**Short version (4–5 marks — e.g. "State any five biblical evidences of the resurrection"):** List, one line each: (1) the empty tomb, confirmed by both friendly and hostile witnesses; (2) the post-resurrection appearances to over 500 people (1 Cor. 15:6), including sceptics like Thomas and enemies like Paul; (3) the transformed, fearless behaviour of the disciples, who went from hiding to being willing to die for their testimony; (4) the graveclothes left undisturbed in the tomb (John 20:6-7), inconsistent with grave-robbery; (5) the failure of Jewish/Roman authorities — who had every motive and the guarded tomb — to ever produce a body.

**Full version (8–12 marks — "Using FOUR/FIVE/SIX points, disprove a critic who denies the resurrection"):** Structure it as *critic's claim → your rebuttal*, since "disprove a critic" wants argumentation, not a bare list:
1. **The empty tomb is undisputed even by opponents.** The earliest Jewish response to the resurrection (Matt. 28:11-15 — "the disciples stole the body") *concedes the tomb was empty*; it only disputes the explanation. An empty tomb is common ground even to hostile witnesses.
2. **The "stolen body" theory fails against the facts.** A Roman guard was posted (Matt. 27:62-66); grave robbery under guard, with graveclothes neatly left behind rather than taken with the body, and disciples later dying for a story they knew was a lie, is not a credible criminal profile.
3. **Multiple, varied, simultaneous eyewitnesses.** Paul lists over 500 witnesses "most of whom are still alive" at the time of writing (1 Cor. 15:6) — a direct, falsifiable challenge to contemporaries to go and check, which no one on record ever refuted.
4. **The hallucination theory cannot explain group and varied appearances.** Hallucinations are individual, private, and expected experiences; the resurrection appearances happened to groups, to sceptics who weren't expecting it (Thomas), and to an outright enemy (Paul on the Damascus road) — psychologically inconsistent with mass hallucination.
5. **The radical, sudden transformation of the disciples.** Cowering behind locked doors (John 20:19) to boldly preaching the resurrection in the very city where Jesus was executed, weeks later (Acts 2), and ultimately being martyred for it — a change best explained by their genuinely having seen the risen Christ, since people do not willingly die for what they know to be a fabrication.
6. **The explosive, otherwise-inexplicable rise of the Church itself** from a small, terrified, Jewish sect into a movement proclaiming a crucified-and-risen Messiah — a message that was a scandal to Jews and foolishness to Greeks (1 Cor. 1:23) — is historically hard to account for without a genuinely extraordinary founding event.

Pick however many points the mark allocation calls for; each point above is a self-contained ~2-mark unit, so a 4-point/8-mark question = points 1–4, a 6-point/12-mark question = all six.

### 5.3 Book of James — true vs false / genuine faith — GUARANTEED (§3.3)

**Short version (2–4 marks — "distinguish/differentiate true faith from false faith"):** True faith *produces works/action* as evidence (James 2:14-17, "faith without works is dead"); false faith is mere intellectual assent — "even the demons believe, and shudder" (James 2:19) — belief without transformed behaviour.

**Full version (8–12 marks — "using EIGHT characteristics, differentiate..." or "discuss characteristics of genuine faith"):**
1. **Genuine faith perseveres under trial** (James 1:2-4) — it treats testing as producing endurance and maturity, rather than causing abandonment of belief.
2. **Genuine faith seeks wisdom from God, not self** (James 1:5-8) — it asks in confident, undoubting prayer rather than relying on human reasoning alone.
3. **Genuine faith controls the tongue** (James 3:1-12) — false faith may "talk religious" while the same mouth curses others; a "bridled tongue" is proof of a bridled heart.
4. **Genuine faith produces works, not just profession** (James 2:14-26) — Abraham's faith was "completed" by his works (offering Isaac); Rahab's faith was shown by her actions (hiding the spies). Faith and works are not opposites — works are faith's visible fruit.
5. **Genuine faith is impartial** (James 2:1-9) — it does not show favouritism to the rich over the poor; false religiosity discriminates.
6. **Genuine faith produces practical compassion** (James 1:27, 2:15-16) — "pure religion" is caring for orphans/widows; faith that sees a need and offers only words ("be warmed and filled") without meeting it is dead.
7. **Genuine faith is humble, not self-exalting** (James 4:6-10) — "God opposes the proud but gives grace to the humble."
8. **Genuine faith submits its plans to God's will** (James 4:13-17) — rather than boasting "today or tomorrow we will go... and make a profit," it holds plans loosely: "If the Lord wills."

For a 6-point answer, use points 1, 3, 4, 5, 6, 7. For an 8-point answer, use all eight. Whenever the question is specifically about *false* faith/false teachers, invert each point (false faith: collapses under trial, self-reliant, unbridled speech, all talk no action, partial/favours status, all words no compassion, proud, presumptuous about the future).

### 5.4 Book of Acts — themes/purposes — HIGH (§3.4)

**Short version (2–4 marks — "state purposes/motives of writing Acts"):** (1) to record the historical fulfilment of Christ's Great Commission and Acts 1:8 mandate (Jerusalem → Judea/Samaria → ends of the earth); (2) to demonstrate the Holy Spirit's empowering work in the early church; (3) to legitimise Paul's apostolic ministry and the Gentile mission theologically, for Luke's patron Theophilus.

**Full version (8–12 marks — "describe main themes" or "explain how Acts 1:8 was fulfilled"):**
1. **Geographical expansion as the book's organising spine.** Acts 1:8 — "you will be my witnesses in Jerusalem (chs. 1–7), and in all Judea and Samaria (chs. 8–9), and to the ends of the earth (chs. 10–28)" — is not incidental but Luke's literary outline for the entire book.
2. **The Holy Spirit as the true protagonist.** Pentecost (Acts 2) inaugurates the church's mission; the Spirit repeatedly directs (Philip to the Ethiopian, Peter to Cornelius, the Antioch church to send out Paul and Barnabas) — the book could fairly be called "Acts of the Holy Spirit through the Apostles."
3. **The Gentile mission's legitimacy.** Cornelius's conversion (ch. 10), the Jerusalem Council (ch. 15) settling that Gentiles need not become Jews first, and Paul's three missionary journeys collectively answer the early church's central controversy: is the gospel for Jews only, or for all nations?
4. **The church's growth despite persecution.** Stephen's martyrdom (ch. 7), Herod's persecution (ch. 12), repeated imprisonments of Paul — Luke shows opposition consistently *accelerating* rather than stopping the gospel's spread ("the word of God continued to increase," Acts 6:7, 12:24, 19:20).
5. **Continuity between Jesus' ministry and the church's.** Acts is explicitly framed as volume two of Luke's Gospel (Acts 1:1 — "the first book... about all Jesus began to do and teach"), implying the church now continues what Christ began.
6. **Practical lessons for career/life** (a common secondary sub-part): the apostles' boldness despite threats (Acts 4:13, 4:29-31), their commitment to prayer and Scripture before major decisions (Acts 1:14, 6:4), and their willingness to suffer for conviction, model professional courage and integrity.

### 5.5 False teachers — characteristics and damages — HIGH (§3.5)

**Short version (4 marks):** False teachers are commonly marked by (1) denying core truths about Christ's person or work (2 Peter 2:1, 1 John 4:1-3), (2) greed/exploiting followers financially (2 Peter 2:3, Jude 11), (3) immoral, licentious living they excuse by twisting grace (Jude 4), and (4) a divisive, arrogant spirit that fractures the church (Jude 19).

**Full version (8–12 marks — "characteristics" + "damages to society"):**
*Characteristics:*
1. **Doctrinal deception** — they "secretly bring in destructive heresies," even denying Christ (2 Peter 2:1).
2. **Greed and exploitation** — "in their greed they will exploit you with false words" (2 Peter 2:3); Jude compares them to Balaam, who prophesied for profit.
3. **Moral licence disguised as liberty** — they "pervert the grace of our God into sensuality" (Jude 4), teaching that grace removes moral accountability.
4. **Arrogant, divisive speech** — "loud-mouthed boasters," "grumblers, malcontents" who cause schisms (Jude 16, 19).
5. **A form of godliness without genuine transformation** — outwardly religious language masking an unchanged, self-serving life (echoes James' "faith without works").
6. **Following natural instinct rather than the Spirit** — "worldly-minded, devoid of the Spirit" (Jude 19).

*Damages to individuals/society (use whichever mark-count is asked):* (a) leads believers into doctrinal error and eventual apostasy; (b) causes financial exploitation of vulnerable, often poor, followers; (c) normalises sexual and moral sin under a religious guise; (d) fractures church unity through divisive factions; (e) discredits genuine Christianity in the eyes of outsiders (reputational damage to the wider church); (f) in extreme cases produces destructive cultic movements — the Kenyan **Shakahola tragedy** is explicitly referenced in one 2024 paper as a real-world case to cite here, and is a strong, exam-relevant contemporary illustration.

### 5.6 "Pauline Epistles" mega-block — the single most-repeated question — HIGH/verbatim (§3, repeat #2)

This exact combined question (with its internal OR) has appeared, word for word, at least 5 times. Prepare it as one rehearsed answer.

**Part (a) — "Explain the classification of Pauline epistles" (8 marks):** Paul's 13 letters are traditionally grouped into four categories by occasion and audience:
1. **Early/Missionary Epistles** — Galatians, 1 & 2 Thessalonians — written during his missionary journeys to newly-planted churches facing early doctrinal/practical questions.
2. **Travel/Major Epistles** — Romans, 1 & 2 Corinthians, Galatians — theologically weighty letters written during his active travelling ministry, addressing doctrine and church problems in depth.
3. **Prison Epistles** — Ephesians, Philippians, Colossians, Philemon — written while Paul was under Roman imprisonment, marked by themes of joy, unity in Christ, and the church as Christ's body despite his confinement.
4. **Pastoral Epistles** — 1 & 2 Timothy, Titus — written late in Paul's ministry to individual younger co-workers, giving practical guidance on church leadership, order, and sound doctrine.

**Part (b) — "Discuss the major Themes and Challenges in the church of Corinth and its relevance to our contemporary family and Nation" (12 marks):** The Corinthian church, in a wealthy, morally loose port city, faced: (1) **divisions/factionalism** — members aligning behind Paul, Apollos, or Cephas rather than Christ (1 Cor. 1:10-13); (2) **sexual immorality**, including a case worse than the pagans tolerated (1 Cor. 5); (3) **lawsuits between believers** in secular courts (1 Cor. 6); (4) **disputes over marriage, singleness, and divorce** (1 Cor. 7); (5) **disorder in worship and abuse of spiritual gifts**, especially tongues without interpretation (1 Cor. 12–14); (6) **doubt about the resurrection** (1 Cor. 15). Contemporary relevance: Kenyan churches and families today wrestle with the same root issues — tribal/political factionalism replacing unity in Christ, sexual immorality normalised by culture, believers suing each other publicly instead of resolving disputes internally, confusion over marriage roles, and worship disorder or showmanship — Paul's remedy in each case (Christ-centred unity, church discipline exercised in love, internal reconciliation, biblical marriage teaching, order "for edification") applies directly.

**The OR-branch, if you choose it instead of (a)+(b):**
- *"State any five biblical evidences of the resurrection of Jesus Christ" (5 marks)* — use §5.2's five-point short version.
- *"Explain the theme of the book of Philemon and its relevance to our personal, family and nation life" (5 marks)* — Philemon's theme is **forgiveness and reconciliation transforming a social relationship** (master–slave) through the gospel: Paul appeals to Philemon to receive back the runaway slave Onesimus "no longer as a slave but... as a beloved brother" (v.16). Relevance: the gospel doesn't just save souls abstractly, it concretely restructures how we treat people we have power over — employers/employees, family conflicts, national reconciliation across ethnic/political lines all mirror this pattern of gospel-grounded restored relationship.
- *"Explain the major themes in the book of Philippians and its relevance to our personal and professional life" (10 marks)* — Philippians' major themes: **joy in all circumstances** (even from prison — "rejoice in the Lord always," 4:4), **unity through humility**, modelled on Christ's self-emptying (the *kenosis* hymn, 2:5-11 — "have this mind among yourselves"), **contentment** regardless of material circumstance (4:11-13, "I have learned to be content..."), and **partnership in the gospel** (1:5). Professional relevance: joy and contentment that don't depend on external success, humility that prevents workplace rivalry ("do nothing from selfish ambition," 2:3), and Christ's self-emptying as a model of servant leadership.

### 5.7 Book of Hebrews — superiority of Christ — HIGH (§3.7)

**Short version (4 marks — "state claims of superiority"):** Christ is presented as superior to angels (Heb. 1), to Moses (Heb. 3), to the Levitical priesthood (Heb. 7), and to the old sacrificial system (Heb. 9–10).

**Full version (8–12 marks — "defend the superiority of Christ" / "over angels, Moses, priesthood, Judaism"):**
1. **Superior to the prophets** — God's final, complete revelation is *through His Son*, not through fragmentary prophetic words (Heb. 1:1-2).
2. **Superior to angels** — Christ is God's Son, worshipped by angels, seated at God's right hand, not merely a created "ministering spirit" (Heb. 1:4-14).
3. **Superior to Moses** — Moses was a faithful *servant* in God's house; Christ is the *Son*, builder and heir of the house itself (Heb. 3:1-6).
4. **Superior to Joshua** — Joshua gave Israel physical rest in Canaan; Christ offers a greater, eternal Sabbath-rest for God's people (Heb. 4:1-11).
5. **Superior to the Levitical priesthood** — Christ's priesthood is "after the order of Melchizedek," permanent and unrepeatable, unlike the Levitical priests who died and had to be replaced and who first had to offer sacrifice for their *own* sin (Heb. 7).
6. **Superior sacrifice** — Christ offered Himself once for all, achieving what the endlessly repeated animal sacrifices never could — a definitive, complete removal of sin (Heb. 9:11-14, 10:1-14).
7. **Superior covenant** — Christ mediates a "better covenant, enacted on better promises" (Heb. 8:6), fulfilling and surpassing the Old Covenant given through Moses.

Use 4 points for an 8-mark answer (typically 2, 3, 5, 6), all 7 for a 12-14 mark answer.

### 5.8 Synoptic problem & Gospel distinctives — HIGH (§3.8)

**Short version (2–4 marks — "differentiate Synoptic Gospels from Gospel of John"):** Matthew, Mark, and Luke ("Synoptics") share a common outline, much verbal overlap, and largely narrate the same events from a similar viewpoint; John is theologically distinct — omits most Synoptic material, includes long discourses and "I AM" statements, and states its purpose explicitly as producing belief (John 20:30-31) rather than a chronological life-record.

**Full version (8-12 marks — "special features of each Gospel" or "why the four Gospels were written"):**
- **Matthew** — written to a **Jewish audience**; emphasises Jesus as the promised **Messiah-King**, heavy use of Old Testament fulfilment formulas ("this was to fulfil what was spoken..."), structured around five major teaching discourses (echoing the five books of Moses), includes the Sermon on the Mount.
- **Mark** — the shortest, fastest-paced Gospel, likely written for a **Roman/Gentile audience**; presents Jesus as the **suffering Servant**, emphasises action over discourse ("immediately" recurs constantly), and the cross as the climactic revelation of who Jesus is (the centurion's confession, 15:39).
- **Luke** — written for a **Gentile audience** (addressed to Theophilus), historically careful ("having followed all things closely," 1:3), emphasises Jesus' compassion for the **marginalised** — women, the poor, Samaritans, tax collectors — and is paired with Acts as volume one of a two-part history.
- **John** — written explicitly "so that you may believe that Jesus is the Christ, the Son of God" (20:30-31); structured around seven **"sign" miracles** and seven **"I AM" statements**, presenting Christ's **divinity** more directly and theologically than the Synoptics.
- **Why four separate Gospels rather than one:** each targets a different original audience and emphasis (King/Jew — Servant/Roman — Saviour of all/Gentile — Son of God/universal), together giving a fuller, multi-angled testimony to Christ's person and work, similar to how multiple witnesses strengthen a single testimony rather than weakening it through "disagreement."

### 5.9 Two natures of Christ — humanity and divinity — RARE alone, common as a pairing (§3.9 / repeat #6)

**Short version (4 marks):** *Humanity* — Jesus grew, hungered, thirsted, wept, was tempted, and died, showing genuine human experience (John 11:35, Heb. 4:15). *Divinity* — Jesus forgave sins, accepted worship, claimed pre-existence ("before Abraham was, I am," John 8:58), performed miracles by His own authority, and was raised from the dead, showing genuine deity.

**Full version (8 marks):**
- **Humanity:** born of a woman under normal human birth (Gal. 4:4); experienced physical needs — hunger (Matt. 4:2), thirst (John 19:28), fatigue (John 4:6); experienced real human emotion — wept at Lazarus' tomb (John 11:35), was troubled in the garden (Matt. 26:38); was genuinely tempted (Heb. 4:15) and died a real physical death.
- **Divinity:** exercised divine prerogatives — forgave sins directly ("Son, your sins are forgiven," Mark 2:5-7, which the Pharisees rightly noted only God can do); received worship without rebuke (Matt. 14:33, John 20:28); made explicit self-identification claims ("I and the Father are one," John 10:30; the "I AM" statements deliberately echoing God's name in Exodus 3:14); demonstrated power over nature, disease, and death on His own authority, not as a mere channel; and was vindicated as divine by the resurrection (Romans 1:4).
- Why it matters theologically: both natures are necessary for the atonement to work — He must be fully *human* to represent and die for humanity, and fully *divine* for that death to have infinite, sufficient value to atone for sin (the classic "hypostatic union" doctrine, though the papers never ask for that term itself).

---

## 6. Figures/diagrams to practice from originals

**None.** Every one of the ~28 sittings is text-only essay/short-answer content. There is nothing visual to reproduce from memory (no maps of Paul's journeys to redraw, no timeline diagrams, no charts) — the corpus simply does not test that. Time saved here should go into §5's essay content instead.

---

## 7. Week-by-week study sequence

Today is **14 July 2026**; exam is **mid-October 2026** — roughly **13 weeks** out. This sequence puts foundational/most-frequent material first, since Section A (30 of 70 marks, compulsory) draws heavily on definitions + canon + Gospel/Acts overviews, and later weeks build the Epistle-specific content that dominates Section B choices, finishing with full timed papers.

**Week 1–2 — Foundations (canon, definitions, worldview, inter-testamental background)**
- Memorise the full §5.1 definitions pool cold — these feed directly into 2-mark sub-questions every sitting.
- Build a one-page canon-formation summary: criteria for canonicity, homologoumena vs antilegomena, why each disputed book was debated.
- Learn the inter-testamental period narrative (political/social/religious preparation for Christ) — §3 archetype 11.

**Week 3–4 — The four Gospels**
- One Gospel per 2–3 days: audience, purpose, distinctive emphasis, key structural feature (§5.8).
- Layer in the two-natures-of-Christ content (§5.9) and the "I AM" statements (7 statements, one practical lesson each) while you're already in John.
- Learn the synoptic problem explanation.

**Week 5 — Book of Acts**
- Full run-through of §5.4: Acts 1:8 structure, Holy Spirit's role, Gentile mission, persecution/growth pattern, career-application angle.

**Week 6–7 — Pauline Epistles (the highest-yield block)**
- Start with the four-category classification (§5.6a) — this unlocks every other Pauline question, since "which category is this letter in" recurs constantly.
- Memorise the §5.6 mega-block in full (Corinthian problems + Philemon theme + Philippians themes) — this is your single highest-probability verbatim repeat.
- Add Galatians, Colossians, Titus, Thessalonians themes at a lighter pass (each has appeared as a standalone theme question but less frequently).

**Week 8 — General Epistles I: James and Hebrews**
- James: full true-faith/false-faith 8-point list (§5.3), memorised both directions (genuine vs false).
- Hebrews: full 7-point superiority argument (§5.7).

**Week 9 — General Epistles II: 1 & 2 Peter, false teachers, Jude/2 Peter**
- 1 & 2 Peter suffering-and-persecution content.
- False teachers characteristics + damages (§5.5), including the Shakahola contemporary-application angle — practice writing this as an application paragraph, since several 2024+ papers explicitly ask you to connect it to a modern Kenyan scenario.

**Week 10 — Resurrection, second coming, Revelation**
- Resurrection evidences full argumentative version (§5.2) — write it out from memory at least twice this week.
- Second coming practical-implications questions.
- Revelation: schools of interpretation + Millennium views, at a lighter pass (lowest-frequency tier, but occasional 20-mark Section B questions rest entirely on it).

**Week 11 — Integration and weak-spot triage**
- Redo the full topic frequency table (§2-3) as a self-test: for each GUARANTEED and HIGH item, can you write a complete answer from memory without notes? Anything you can't, that's your remaining priority.
- Re-read every *worldview* question across the recent (2021+) papers — this is a newer syllabus addition and under-represented in older material, so make sure you're not neglecting it just because its raw frequency count is lower.

**Week 12 — First full timed past paper**
- Sit one complete Section A + 2 Section B questions, 2 hours, no notes, using a genuine past paper you haven't specifically drilled (e.g. the 2025 or 2026 Diploma/Degree sittings you haven't already memorised answers for).
- Mark yourself against the mark allocations, not just "did I know the content" — check you hit the *number* of points the question asked for (a "FOUR points" question with three points loses a mark even if all three are correct).

**Week 13 — Final timed papers + gap closing**
- Sit 2 more timed past papers (mix Degree and Diploma versions), focusing on speed and hitting Section B's 20-minute-per-12-marks pacing.
- Final light pass over §5.1 definitions and the §3 verbatim-repeat list the day before the exam — these are your fastest, most reliable marks and the ones easiest to lose to nerves if not freshly reviewed.
