# PHYS 120 — Basic Electronics — Retake Revision Guide
Kabarak University · Main Campus · Compiled from 18 supplied past-paper files (15 distinct papers after de-duplication) · Retake sitting: mid-October 2026 · Compiled 04 August 2026

---

## 0. Papers used (source list)

| # | Sitting / date as printed | Book ID | Notes |
|---|---|---|---|
| **P1** | 2nd Sem 2020/2021, Y1S1 (no date/time printed) | 501 | **Exact duplicate of P4** — counted once as **P1/P4** |
| **P2** | Friday 27/03/2009, 9:00–11:00 AM, 2008/2009, Y1S2 | 3053 | Oldest paper; only 3 optional Section-B questions. Kept in the count because its content visibly recurs in P8/P14/P18 |
| **P3** | 18/08/2021, 9:00–11:00 AM, 2nd Sem 2020/2021, Y1/S2 Regular | 5256 | |
| **P4** | 2nd Sem 2020/2021, Y1S1 | 5547 | **Duplicate of P1** — not counted separately |
| **P5** | 13/04/2022, 11:30–1:30 PM, 1st Sem 2022, Y1S1/Y1S2 | 7295 | **Duplicate of P6** — counted once as **P5/P6** |
| **P6** | 13/04/2022, 11:30–1:30 PM, 1st Sem 2022 | 7403 | Same paper as P5 (one mark allocation dropped in extraction) |
| **P7** | 14/04/2023, 11:30–1:30 PM, 1st Sem 2023, Y1S2 | 8441 | Question numbering garbled (two blocks labelled "QUESTION 3", no "QUESTION 4" header) |
| **P8** | 15/08/2023, 11:30–1:30 PM, 2nd Sem 2023, Y1S2 | 9131 | Heavy overlap with P14 but **not** identical |
| **P9** | 26/07/2022, 2:00–4:00 PM, 2nd Sem 2022, Y1/S2 **Part-time (B.Ed)** | 9437 | **Near-identical reissue = P12**; counted once as **P9/P12** |
| **P10** | 05/12/2023, 11:30–1:30 PM, 3rd Sem 2023, Y1/S2 Regular | 10618 | |
| **P11** | 11/04/2024, 9:00–11:00 AM, 1st Sem 2024, Y1S2 Regular | 12149 | |
| **P12** | 11/04/2024, 9:00–11:00 AM, 1st Sem 2024, Y1/S2 **Part-time (B.Ed)** | 12627 | Same question set as P9 (only mark values nudged) — counted with P9 |
| **P13** | 26/08/2024, 9:00–11:00 AM, 2nd Sem 2024, Y1S2 Regular | 13792 | |
| **P14** | 02/12/2024, 9:00–11:00 AM, 3rd Sem 2024, Y1S2 | 14687 | ≈P8 in Q1/Q3, but Q2 and Q4 differ |
| **P15** | 25/03/2025, 11:30–1:30 PM, 1st Sem 2025, Y1S1/Y1S2 | 16286 | Section A sub-marks sum to **31**, not 30 (see §1) |
| **P16** | 30/07/2025, 2:00–4:00 PM, 2nd Sem 2025, Y1S1/Y1S2 | 17325 | |
| **P17** | 03/12/2025, 9:00–11:00 AM, 3rd Sem 2025, Y1S1/Y1S2 Regular | 18340 | Contains a data **table** (bandgaps) that survived extraction |
| **P18** | 14/04/2026, 2:00–4:00 PM, 1st Sem 2026, Y1S2 | 19351 | Most recent paper — highest predictive weight |

**Working set for frequency analysis = 15 distinct papers:**
P1/P4, P2, P3, P5/P6, P7, P8, P9/P12, P10, P11, P13, P14, P15, P16, P17, P18.

### Extraction-quality warnings (read this before trusting any figure)
- **All circuit diagrams are missing.** Every paper's figures came through as blank, `[pic]`, or nothing at all. Component values printed *inside* diagrams are lost — see §6.
- **P7, P8, P9, P12, P14, P18** are plain-text conversions in which special characters collapsed: `(` stands variously for **Ω**, **β** and **µ** (e.g. `( =100` = β = 100; `20(A` = 20 µA; `10((` = 10 Ω; `200 k(` = 200 kΩ).
- **P7, P8, P14, P18** each end with orphaned text-box labels: `200 k(`, `2 V`, `6k(`, `Vcc`. These are almost certainly the labels of the recurring fixed-bias transistor figure ("β = 100, V_BE = 0.5 V, V_CC = 15 V") — i.e. **R_B = 200 kΩ, base supply = 2 V, R_C = 6 kΩ**. §4.4 solves the question with those values but **you must confirm them against the original PDFs**; I am inferring them from stray labels, not reading them off a diagram.
- **P5/P6 print "Boltzmann's constant = K_B = 1.38 × 10⁻³⁸ J/K"** — a typo for 1.38 × 10⁻²³ J/K (see §4.2 flag).
- **P15** repeats the "silicon vs wood" sub-question twice (parts a-iii and f-i) and its Section-A marks total 31; treat as a printing slip.
- **P17** presents Section A/B inside a table; row boundaries are ragged but all question text is legible.

---

## 1. Exam structure (as actually observed)

- **Time: 2 hours** in every paper. Start times vary by sitting: 9:00–11:00 AM (P2, P3, P11, P12, P13, P14, P17), 11:30–1:30 PM (P5/P6, P7, P8, P10, P15), 2:00–4:00 PM (P9, P16, P18). P1/P4 print no time. **Check your own retake timetable.**
- **Total = 70 marks.** Section A = 30, Section B = 2 × 20 = 40. Stated explicitly from P3 (2021) onward: *"SECTION A (COMPULSORY) TOTAL MARKS FOR THIS SECTION IS 30"* / *"SECTION B TOTAL MARKS FOR THIS SECTION IS 40… ANSWER ANY TWO."*
- **Section A: Question 1, compulsory, 30 marks**, split into **8–14 lettered sub-parts** worth 1–6 marks each. Always a mixed bag: symbol drawings, one-line definitions, 2–3 mark numericals (β, V_bi, rectifier averages), and one or two 5–6 mark theory chunks.
- **Section B: answer ANY TWO of four (Q2–Q5), 20 marks each.** The single exception is **P2 (2009)**, which offered only **three** optional questions (Q2–Q4). Every paper from P1/P4 (2021) onward offers four.
- **Constants sheet** is printed on most papers (k_B, q, sometimes "Room Temperature = 300 K", π, and in P17 Planck's constant). It is *not* printed on P1/P4, P7 or P16-in-part — so **memorise the thermal voltage shortcut V_T ≈ 25.9 mV at 300 K** as insurance.
- **Two paper "families" exist and they matter for the retake:**
  - **Family A — Regular/mainstream stream** (P1/P4, P3, P5/P6, P7, P8, P10, P11, P13, P14, P15, P16, P17, P18): heavy on β calculations, V_bi, Shockley, load lines, rectifiers, JFETs.
  - **Family B — B.Ed part-time** (P9/P12): shorter, more descriptive, contains a **20-mark essay** ("ten applications of semiconductors in daily life") and the RB/RL design question. If your retake is on the part-time paper, weight §5.13–§5.15 heavily.
- **Practical implication:** Section A is 43% of the paper and is stuffed with the *same* recurring sub-questions year after year (§2). Master Section A first — it is the densest mark-per-hour material in the unit. For Section B, prepare **three** of the four recurring big blocks (rectifiers/diodes, BJT bias+load line, FET/JFET, doping/junction theory) so you always have two answerable questions.

---

## 2. Topic frequency analysis (15 distinct papers)

Paraphrases and near-verbatim repeats count as one archetype. **★** = numerically identical wording across sittings.

| # | Archetype | Papers | Freq | Band |
|---|---|---|---|---|
| 1 | **Doping / structure of semiconductors → how p-type is formed** (2–6 marks; incl. "2D crystal illustration", "acceptor atoms") | P2, P3, P5/P6, P7, P9/P12, P10, P11, P13, P15, P16, P17, P18 | 12/15 | **Guaranteed** |
| 2 | **JFET / MOSFET**: unipolar reason, gate control of channel, drain curves, I_DSS & V_P, regions of operation | P1/P4, P2, P5/P6, P7, P8, P10, P11, P13, P14, P16, P17, P18 | 12/15 | **Guaranteed** |
| 3 | **Depletion layer / barrier-potential formation in a pn junction** (3–5 marks) | P1/P4, P5/P6, P7, P8, P10, P11, P13, P14, P15, P17, P18 | 11/15 | **Guaranteed** |
| 4 | **Diode I/V characteristics + "describe an experiment/lab circuit to obtain them"** (2–9 marks) | P5/P6, P7, P8, P10, P11, P13, P14, P15, P16, P17, P18 | 11/15 | **Guaranteed** |
| 5 | **BJT operating regions (cutoff / saturation / active linear / breakdown) + required bias conditions**, marked on CE characteristics | P1/P4, P3, P5/P6, P7, P9/P12, P10, P11, P13, P15, P16, P17 | 11/15 | **Guaranteed** |
| 6 | **Built-in potential barrier V_bi calculation** (3 number-sets, §4.2) | P1/P4, P5/P6, P7, P10, P11, P13, P14, P15, P16, P17 | 10/15 | **Guaranteed** |
| 7 | **FET vs BJT** (comparisons / advantages of FETs / disadvantages of BJTs) | P1/P4, P2, P5/P6, P7, P8, P10, P11, P14, P16, P18 | 10/15 | **Guaranteed** |
| 8 | **Band gap: define / use it to classify conductor–semiconductor–insulator / label Figure 1 band diagrams** | P1/P4, P2, P5/P6, P7, P8, P11, P14, P16, P17, P18 | 10/15 | **Guaranteed** |
| 9 | **Draw circuit symbols** (PNP, NPN, Zener, rectifier diode, LED, N-channel JFET) | P1/P4, P3, P7, P10, P11, P13, P15, P16, P17, P18 | 10/15 | **Guaranteed** |
| 10 | **β_DC from I_E = 2.8 mA, I_B = 20 µA ★** (identical numbers every time, 2–3 marks) | P3, P5/P6, P7, P10, P13, P15, P16, P17 | 8/15 | **Guaranteed** |
| 11 | **BJT bias numeric: β = 100 (P15/P18: 150), V_BE = 0.5 V, V_CC = 15 V → I_B, I_C, I_E, V_CE, V_CB + load line/Q-point ★** | P7, P8, P10, P13, P14, P15, P16, P18 | 8/15 | **Guaranteed** |
| 12 | **Shockley diode current, I_S = 10⁻¹⁴ A, v_F = +0.70 V, v_R = −0.70 V, "which is smaller and why" ★** (P17 → T = 400 K; P16 → I_S = 10 nA; P3 → I_S "0.1 A" reverse 10 V) | P3, P5/P6, P7, P13, P15, P16, P17, P18 | 8/15 | **Guaranteed** |
| 13 | **Draw CB / CE npn biasing circuits** (1–2 marks each) | P7, P8, P10, P13, P14, P15, P16, P17 | 8/15 | **Guaranteed** |
| 14 | **Donor / acceptor impurity examples (two each)** (incl. "why are they called acceptors") | P1/P4, P5/P6, P7, P11, P13, P15, P17, P18 | 8/15 | **Guaranteed** |
| 15 | **Temperature behaviour: negative temp. coefficient of resistance / metals vs semiconductors** | P2, P3, P8, P10, P13, P14, P15, P18 | 8/15 | **Guaranteed** |
| 16 | **Waveform-output questions from a printed figure** (clipper, clamper, zener limiter, square-wave input, "R_L voltage waveform") | P3, P7, P8, P13, P14, P15, P16, P17 | 8/15 | **Guaranteed** *(figure-locked — §6)* |
| 17 | **Full-wave / bridge rectifier: circuit + operation + waveforms + advantages of bridge** | P2, P5/P6, P7, P8, P14, P16, P18 | 7/15 | High-frequency |
| 18 | **Rectifier numericals** (I_dc, V_dc, rms of half-secondary, ac power, P_dc) | P2, P5/P6, P7, P8, P14, P17, P18 | 7/15 | High-frequency |
| 19 | **Voltage multiplier (doubler / tripler / quadrupler): name it, explain, find voltage on each capacitor / across AB** (V_in = 10 V or 12 V) | P1/P4, P5/P6, P7, P10, P11, P16, P17 | 7/15 | High-frequency |
| 20 | **LED**: how it works / lighting circuit max current (V_BE = 0.6 V, gain 90) / 7-segment display of a digit | P3, P5/P6, P9/P12, P13, P15, P16, P17 | 7/15 | High-frequency |
| 21 | **Voltage-divider bias: equivalent circuit, V_B(eq), R_B(eq), estimate I_C & V_CE, its advantage** | P2, P3, P11, P13, P15, P18 | 6/15 | High-frequency |
| 22 | **Threshold voltage & breakdown voltage explained from Si I/V curve** | P7, P8, P10, P14, P16, P18 | 6/15 | High-frequency |
| 23 | **Zener: reverse characteristic, how it regulates, how V_Z is determined, limiting circuits** | P3, P7, P8, P13, P14, P16 | 6/15 | High-frequency |
| 24 | **"Collector made larger than other regions" + "BJT slower switching than FET"** | P1/P4, P7, P8, P11, P14, P18 | 6/15 | High-frequency |
| 25 | **Radio amplifier stage: β_DC = 85 (P1/P4) or 90; current through R2/R4, V_CE of TR2, load line, connection mode, why multi-stage** | P1/P4, P11, P13, P15, P16 | 5/15 | High-frequency |
| 26 | **"What is the value of β_DC of the transistor in Figure 2?" (3 marks)** | P1/P4, P7, P8, P14, P18 | 5/15 | High-frequency |
| 27 | **THREE excitation mechanisms in semiconductors** (P9/P12: "three ways of increasing current flow") | P9/P12, P10, P13, P15, P17 | 5/15 | High-frequency |
| 28 | **Four advantages of semiconductor devices over vacuum tubes** | P2, P8, P14, P15, P18 | 5/15 | High-frequency |
| 29 | **Methods of fabricating pn junctions** (grown junction, alloying; "state FOUR") | P1/P4, P3, P14, P17, P18 | 5/15 | High-frequency |
| 30 | **Fixed-bias circuit: "show the bias method is unstable" + load line & Q-point** (V_BE = 0.7 V; **P5/P6 print 7 V**) | P5/P6, P7, P10, P15, P17 | 5/15 | High-frequency |
| 31 | **Zener voltage regulator: "which element dictates the maximum source voltage / input 30 V DC, estimate output / explain operation" ★** | P5/P6, P7, P10, P11 | 4/15 | High-frequency |
| 32 | **Half-wave rectifier: circuit + operation, average value, V_dc from 15 V rms into 1 kΩ, waveforms** | P9/P12, P16, P17, P18 | 4/15 | High-frequency |
| 33 | **Minority-carrier origin (1 mark)** | P7, P8, P10, P14 | 4/15 | High-frequency |
| 34 | **Transistor as a switch / I_C(sat), I_B for saturation, minimum V_IN** | P8, P9/P12, P11, P14 | 4/15 | High-frequency |
| 35 | **Semiconductor class examples** (oxide, ternary, binary, elemental — two each) | P13, P14, P15, P18 | 4/15 | High-frequency |
| 36 | **Diode applications (list four / explain three with examples / signal detection & logic gates)** | P9/P12, P13, P16, P18 | 4/15 | High-frequency |
| 37 | **α_DC calculation** (P8/P14: I_C = 8.23 mA, I_E = 8.69 mA; P18: I_C = 10.5 mA, I_B = 100 µA) | P8, P14, P18 | 3/15 | Occasional |
| 38 | **Base current 50 µA + 5 V across R_C → find β_DC** | P13, P15, P16 | 3/15 | Occasional |
| 39 | **Dark-activated relay, 100 K pot, phototransistor — explain operation ★** | P3, P10, P13 | 3/15 | Occasional |
| 40 | **"Silicon converts sunlight to electricity but wood cannot — why?"** | P10, P13, P15 | 3/15 | Occasional |
| 41 | **PNP vs NPN difference** | P8, P9/P12, P14 | 3/15 | Occasional |
| 42 | **JFET transfer curve for I_DSS = 12 mA, V_P = 6 V (well-biased circuit + sketch)** | P1/P4, P5/P6, P17 | 3/15 | Occasional |
| 43 | **Definitions: semiconductor, hole, conduction band, energy gap, biasing** | P16, P17, P18 | 3/15 | Occasional |
| 44 | **JFET drain-current numeric from I_DSS & V_GS(off)** (2N5459: 9 mA, −8 V; P8: gate-bias Q-point) | P5/P6, P8 | 2/15 | Occasional |
| 45 | **Op-amp block** (golden rules, inverting gain −R2/R1, integrator, negative feedback A = 100, β = 0.1; P1/P4: I_in, I_f, V_out, closed-loop gain) | P1/P4, P2 | 2/15 | Occasional |
| 46 | **Barrier potential's effect on carrier mobility & how it is overcome** | P13, P15 | 2/15 | Occasional |
| 47 | **Average DC current through R_L (from figure)** | P13, P15 | 2/15 | Occasional |
| 48 | **BJT terminals & functions / classify transistors by family tree** | P16, P18 | 2/15 | Occasional |
| 49 | **20-mark essay: importance/ten applications of semiconductors in daily life** | P9/P12 | 1/15 (2 files) | Rare (but 20 marks) |
| 50 | **SIX computer functions/parts requiring electronics (12 marks)** | P1/P4 | 1/15 | Rare (but 12 marks) |
| 51 | **Design R_B and R_L for I_C = 10 mA, V_CE = 5 V, β = 90, V_BE = 0.6 V** | P9/P12 | 1/15 | Rare |
| 52 | **β_DC & I_E for I_B = 50 mA (sic), I_C = 3.65 mA** | P9/P12 | 1/15 | Rare |
| 53 | **I_B, I_C, I_E, V_BE, V_CE, V_CB with β_DC = 150 (Fig 4–9)** | P9/P12 | 1/15 | Rare |
| 54 | **Derive intrinsic conductivity + numeric (µ_p = 0.055, µ_n = 0.145, n_i = 1.5625 × 10¹⁶ m⁻³)** | P3 | 1/15 | Rare |
| 55 | **Resistance of an n-type Si bar (0.1 cm, 100 µm², 5 × 10¹⁸ cm⁻³, µ = 0.132)** | P3 | 1/15 | Rare |
| 56 | **Photon-excitation table: 400 nm vs Si/GaP/GaN bandgaps** | P17 | 1/15 | Rare |
| 57 | **Describe an experiment for transistor characteristics (11 marks)** | P9/P12 | 1/15 | Rare |
| 58 | **Compare half-wave vs full-wave (circuitry, waveforms, efficiency, V_out) with formulas** | P16 | 1/15 | Rare |

---

## 3. Ranked archetypes — study priority order

### BAND 1 — GUARANTEED (8–12 of 15 papers). Do these until reflexive.
1. **p-type doping / semiconductor structure** (#1) — 12/15, appears in both Section A *and* B.
2. **JFET/MOSFET operation, unipolarity, drain curves, I_DSS/V_P** (#2) — 12/15.
3. **Depletion layer & barrier potential formation** (#3) — 11/15.
4. **Diode I/V characteristics + the lab experiment description** (#4) — 11/15, often 6–9 marks.
5. **BJT regions + bias conditions** (#5) — 11/15.
6. **V_bi calculation** (#6) — 10/15; three number-sets, two of them contain an impossible n_i (§4.2).
7. **FET vs BJT comparison** (#7) — 10/15.
8. **Band gap definition + classification of materials** (#8) — 10/15.
9. **Circuit symbols** (#9) — 10/15, free marks.
10. **β from I_E = 2.8 mA, I_B = 20 µA** (#10) — 8/15, identical numbers every time.
11. **β = 100 / V_BE = 0.5 V / V_CC = 15 V bias numeric + load line** (#11) — 8/15.
12. **Shockley diode current at ±0.70 V** (#12) — 8/15.
13. **CB / CE biasing circuit sketches** (#13) — 8/15.
14. **Donor/acceptor examples** (#14) — 8/15.
15. **Negative temperature coefficient / metals vs semiconductors** (#15) — 8/15.
16. **Waveform-from-figure questions** (#16) — 8/15, but you cannot rehearse these without the original diagrams (§6).

### BAND 2 — HIGH-FREQUENCY (4–7 of 15)
17. Full-wave/bridge rectifier theory (#17) · 18. Rectifier numericals (#18) · 19. Voltage multiplier (#19) · 20. LED family (#20) · 21. Voltage-divider bias (#21) · 22. Threshold & breakdown voltage (#22) · 23. Zener characteristics/regulation (#23) · 24. "Collector larger / BJT slower than FET" (#24) · 25. Radio amplifier TR2 stage (#25) · 26. "β_DC of transistor in Figure 2" (#26) · 27. Three excitation mechanisms (#27) · 28. Advantages over vacuum tubes (#28) · 29. pn-junction fabrication methods (#29) · 30. Fixed-bias instability + load line (#30) · 31. 30 V zener regulator (#31) · 32. Half-wave rectifier (#32) · 33. Minority-carrier origin (#33) · 34. BJT as switch / saturation design (#34) · 35. Semiconductor class examples (#35) · 36. Diode applications (#36).

### BAND 3 — OCCASIONAL (2–3 of 15)
37. α_DC calc · 38. 50 µA / 5 V across R_C → β · 39. Dark-activated relay · 40. Silicon vs wood · 41. PNP vs NPN · 42. JFET transfer curve I_DSS = 12 mA, V_P = 6 V · 43. Short definitions (hole, conduction band, biasing) · 44. JFET drain-current numerics · 45. Op-amp block · 46. Barrier potential vs mobility · 47. Average DC current through R_L · 48. BJT terminals / family tree.

### BAND 4 — RARE (1 of 15) — skim only, **except** if you sit the part-time (B.Ed) variant
49. 20-mark semiconductor-applications essay · 50. Six computer parts (12 marks) · 51. R_B/R_L design · 52. β from I_B = 50 mA typo · 53. β = 150 full solve · 54. Intrinsic conductivity derivation · 55. Si-bar resistance · 56. Photon vs bandgap table · 57. Transistor-characteristics experiment · 58. Half- vs full-wave comparison essay.

> If your retake paper is the **part-time / B.Ed** style (P9/P12), items 49–53 and 57 jump to *guaranteed* for you. Both P9 and P12 are 100% covered by: half-wave rectifier, LED, R_B/R_L design, β & I_E, 2D p-type crystal, CE regions, PNP vs NPN, intrinsic vs extrinsic, β = 150 solve, switch conditions, three ways of increasing current, applications essay, transistor experiment, diode applications.

---

## 4. Worked solutions — every recurring numeric archetype

Throughout: **thermal voltage** V_T = k_BT/q.
Using the papers' own constants (k_B = 1.38 × 10⁻²³ J/K, q = 1.602 × 10⁻¹⁹ C):

| T | V_T = k_BT/q |
|---|---|
| 293 K (20 °C) | 1.38e−23 × 293 / 1.602e−19 = 4.0434e−21 / 1.602e−19 = **0.02524 V** |
| 300 K | 1.38e−23 × 300 / 1.602e−19 = 4.140e−21 / 1.602e−19 = **0.02584 V** |
| 320 K | 1.38e−23 × 320 / 1.602e−19 = 4.416e−21 / 1.602e−19 = **0.02757 V** |
| 400 K | 1.38e−23 × 400 / 1.602e−19 = 5.520e−21 / 1.602e−19 = **0.03446 V** |

---

### 4.1 β_DC from I_E and I_B ★ GUARANTEED (8/15 — always the same numbers)
**As printed:** *"Determine β of a transistor if I_E = 2.8 mA and I_B = 20 µA."* (2–3 marks; P3, P5/P6, P7, P10, P13, P15, P16, P17)

```
I_E = I_B + I_C          ⟹  I_C = I_E − I_B
I_B = 20 µA = 0.020 mA
I_C = 2.800 − 0.020 = 2.780 mA
β_DC = I_C / I_B = 2.780 / 0.020 = 139
```
**Answer: I_C = 2.78 mA, β_DC = 139.** Write I_C explicitly — it is usually worth a mark on its own.
Bonus one-liner if asked for α: α = I_C/I_E = 2.78/2.80 = **0.9929** (and α = β/(β+1) = 139/140 = 0.9929 ✓ — a free self-check).

---

### 4.2 Built-in potential barrier V_bi — three variants, one method ★ GUARANTEED (10/15)

**Formula (memorise):**  V_bi = V_T · ln(N_A N_D / n_i²)

#### Variant A — the *correct, physically consistent* one (P5/P6 3b, P7 3b, P10 5c, P17 Q3b)
*"Silicon pn junction at T = 300 K, N_a = 10¹⁶ cm⁻³, N_d = 10¹⁷ cm⁻³, n_i = 1.5 × 10¹⁰ cm⁻³."*
```
N_A N_D / n_i² = (1e16 × 1e17) / (1.5e10)²
               = 1e33 / 2.25e20 = 4.444e12
ln(4.444e12) = ln 4.444 + 12 ln10 = 1.4917 + 27.6310 = 29.123
V_bi = 0.02584 × 29.123 = 0.7526 V
```
**V_bi ≈ 0.75 V** — reassuringly the textbook silicon value.

#### Variant B (P1/P4 2b, P11 3b, P16 Q5d): N_A = 10¹⁹, N_D = 10¹⁸ cm⁻³, **n_i printed as 10²⁰ cm⁻³**, T = 300 K
#### Variant C (P13 2e, P14 4e, P15 2e, P16 1j): N_A = 10²⁰, N_D = 10¹⁷ cm⁻³, **N_i printed as 10²⁰ cm⁻³**, T = 320 K

> **⚠ ERROR FLAG — n_i = 10²⁰ cm⁻³ is physically impossible.** The intrinsic carrier concentration of silicon at 300–320 K is ~1.5 × 10¹⁰ cm⁻³ — ten orders of magnitude smaller — and *the same course prints that correct value in Variant A*. An n_i larger than both doping levels is a contradiction: the material would not be extrinsic at all. Substituting it literally gives
> Variant B: N_AN_D/n_i² = 1e37/1e40 = 1e−3 → ln(1e−3) = −6.908 → V_bi = 0.02584 × (−6.908) = **−0.179 V**
> Variant C: same ratio → V_bi = 0.02757 × (−6.908) = **−0.190 V**
> A negative built-in potential is impossible for a pn junction (the field always opposes majority diffusion). Do **not** hand in a negative answer.
>
> **Exam tactic (earns the method marks):** write one explicit line — *"n_i = 10²⁰ cm⁻³ as printed is not physically possible for Si (n_i ≈ 1.5 × 10¹⁰ cm⁻³ at this temperature, and n_i cannot exceed N_A, N_D); I therefore use n_i = 1.5 × 10¹⁰ cm⁻³."* Then compute normally. (Also worth half a sentence: N_A = 10²⁰ cm⁻³ in Variant C is degenerate doping, above the practical solubility limit for Si dopants, so the Boltzmann-statistics formula is itself only approximate there.)

**Variant B, corrected (n_i = 1.5 × 10¹⁰, T = 300 K):**
```
1e37 / 2.25e20 = 4.444e16
ln(4.444e16) = 1.4917 + 16 × 2.302585 = 1.4917 + 36.8414 = 38.333
V_bi = 0.02584 × 38.333 = 0.9905 V ≈ 0.99 V
```
**Variant C, corrected (n_i = 1.5 × 10¹⁰, T = 320 K):**
```
(1e20 × 1e17) / 2.25e20 = 1e37/2.25e20 = 4.444e16
ln = 38.333
V_bi = 0.02757 × 38.333 = 1.0570 V ≈ 1.06 V
```

> **⚠ Second flag (P5/P6 only):** the constants block prints *"Boltzmann's constant = K_B = 1.38 × 10⁻³⁸ J/K"*. That is a typo for 10⁻²³. Using 10⁻³⁸ gives V_T ≈ 2.6 × 10⁻¹⁷ V and V_bi ≈ 7.5 × 10⁻¹⁶ V — nonsense. State the correction in one line and proceed with 1.38 × 10⁻²³ J/K.

---

### 4.3 Shockley diode current ★ GUARANTEED (8/15)
**Formula:** I = I_S(e^(V/V_T) − 1)

#### 4.3a The standard version (P5/P6 2d, P7 2e, P13 4d, P15 4c, P18 4e): I_S = 10⁻¹⁴ A, v_F = +0.70 V, v_R = −0.70 V, T = 300 K
```
V/V_T = 0.70 / 0.02584 = 27.09
e^27.09 :  e^27 = 5.3204e11 ;  e^0.09 = 1.0942  ⟹ 5.822e11
I_F = 1e−14 × (5.822e11 − 1) ≈ 1e−14 × 5.822e11 = 5.82e−3 A = 5.8 mA

Reverse: e^(−27.09) = 1.72e−12 ≈ 0
I_R = 1e−14 × (1.72e−12 − 1) ≈ −1e−14 A = −10 fA
```
**Which is smaller and why:** the **reverse** current, by ~11 orders of magnitude. Under reverse bias the exponential term collapses to ≈ 0, so I → −I_S, the fixed reverse *saturation* current set only by thermally generated minority carriers; under forward bias the exponential dominates and grows the current enormously.

#### 4.3b P17's T = 400 K variant (same I_S and voltages)
```
V_T(400 K) = 0.03446 V
0.70 / 0.03446 = 20.313
e^20.313 = e^20 × e^0.313 = 4.85165e8 × 1.3675 = 6.635e8
I_F = 1e−14 × 6.635e8 = 6.64e−6 A ≈ 6.6 µA
I_R ≈ −I_S = −1e−14 A
```
Talking point worth a mark: with **I_S held fixed**, raising T raises V_T and therefore *lowers* the current at a fixed 0.70 V. In a real diode I_S itself rises steeply with T, which more than cancels this — say so if asked about temperature effects.

#### 4.3c P16 Q2(d): *"Silicon diode forward biased with 0.7 V, reverse saturation current 10 nA, T = 300 K — calculate the diode current."* (3 marks)
```
I_S = 10 nA = 1e−8 A
I = 1e−8 × 5.822e11 = 5.82e3 A ≈ 5.8 kA
```
> **⚠ Flag:** 5.8 kA is not a real diode current. This is the known artefact of the *ideal* Shockley equation (ideality factor n = 1, no bulk/series resistance) combined with an unusually large I_S. Two defensible exam responses — do one, and say which:
> (i) Present 5.8 × 10³ A and state explicitly that the ideal equation neglects series resistance, which in practice clamps the current to the mA range;
> (ii) Use an ideality factor n = 2 (this course does use a material constant η — P2's constants list "Constant of material for Germanium η_Ge = 1"): 0.70/(2 × 0.02584) = 13.545, e^13.545 = 7.63e5, I = 1e−8 × 7.63e5 = **7.6 mA**, a physically sensible answer.

#### 4.3d P3 4(c): *"Determine the diode current at 20 °C for a silicon diode with I_S = 0.1 A at a reverse-bias potential of 10 V."* (3 marks)
```
T = 20 °C = 293 K ⟹ V_T = 0.02524 V
V = −10 V ⟹ e^(−10/0.02524) = e^(−396) ≈ 0
I = I_S(0 − 1) = −I_S = −0.1 A   (as printed)
```
> **⚠ Flag:** I_S = 0.1 A is absurd for a silicon saturation current (real values are nA–pA; 0.1 **µ**A is the likely intended figure). The *physics being tested* is that reverse current saturates at −I_S and is essentially independent of the reverse voltage — so state that, give −0.1 A "as printed", and add one line: *"if I_S = 0.1 µA was intended, I ≈ −0.1 µA."* You get the concept marks either way.

---

### 4.4 BJT bias solve: β = 100, V_BE = 0.5 V, V_CC = 15 V ★ GUARANTEED (8/15)
**As printed (P7 1j, P8 1j, P10 3d, P13 3d, P14 1j, P16 Q3d, P18 1k; P15 3d and P18 3e use β = 150):**
*"For the circuit shown (fig 1), β = 100, V_BE = 0.5 V and V_CC = 15 V. Find the transistor currents I_B, I_C and I_E / determine V_CB / draw the load-line and mark the Q-point."*

> **Figure values:** the resistors live inside the diagram. The orphaned text-box labels recovered from P7/P8/P14/P18 (`200 k`, `2 V`, `6k`, `Vcc`) indicate a **base-bias circuit with R_B = 200 kΩ fed from a 2 V base source, R_C = 6 kΩ, V_CC = 15 V**. I am inferring this from stray labels, not reading a diagram — **verify on the original before relying on the numbers**. The *method* below is what earns the marks whatever the values turn out to be.

**Base loop (no emitter resistor):**
```
I_B = (V_BB − V_BE)/R_B = (2 − 0.5)/200,000 = 1.5/2e5 = 7.5e−6 A = 7.5 µA
I_C = β I_B = 100 × 7.5 µA = 0.75 mA
I_E = I_C + I_B = 0.75 + 0.0075 = 0.7575 mA
V_CE = V_CC − I_C R_C = 15 − (0.75e−3 × 6000) = 15 − 4.5 = 10.5 V
V_CB = V_CE − V_BE = 10.5 − 0.5 = 10.0 V
```
**Load line and Q-point:**
```
I_C(sat) = V_CC/R_C = 15/6000 = 2.5 mA        (vertical intercept, V_CE = 0)
V_CE(cutoff) = V_CC = 15 V                    (horizontal intercept, I_C = 0)
Q-point = (V_CE = 10.5 V, I_C = 0.75 mA)      → plot near cutoff end
```
**β = 150 version (P15 3d, P18 3e):** I_B is unchanged at 7.5 µA (base loop has no β in it), so
```
I_C = 150 × 7.5 µA = 1.125 mA
I_E = 1.125 + 0.0075 = 1.1325 mA
V_CE = 15 − (1.125e−3 × 6000) = 15 − 6.75 = 8.25 V
Q-point = (8.25 V, 1.125 mA) on the same load line
```
Note the exam point buried here: β changed by 50% and the Q-point moved a long way — that is exactly the **fixed-bias instability** of §4.6.

---

### 4.5 α_DC calculations — Occasional (3/15)
**P8 3(d) and P14 3(d):** *"What is the α_DC when I_C = 8.23 mA and I_E = 8.69 mA?"* (2 marks)
```
α_DC = I_C/I_E = 8.23/8.69 = 0.9471
(cross-check: I_B = 8.69 − 8.23 = 0.46 mA ; β = 8.23/0.46 = 17.9 ; α/(1−α) = 0.9471/0.0529 = 17.9 ✓)
```
**P18 3(d):** *"Calculate α_DC if I_C = 10.5 mA and I_B = 100 µA."* (2 marks)
```
I_E = I_C + I_B = 10.5 + 0.1 = 10.6 mA
α_DC = 10.5/10.6 = 0.9906
(and β = I_C/I_B = 10.5/0.1 = 105 ; α = 105/106 = 0.9906 ✓)
```

---

### 4.6 Fixed-bias instability + load line — High-frequency (5/15)
**As printed (P5/P6 3c, P7 3c, P10 5d, P17 Q3c):** *"A Fixed Bias circuit is presented in Figure 5. (i) Show that the bias method is unstable. (ii) Draw its load line and mark the Q-point (Take V_BE = 0.7 V)."*

**The "show it is unstable" proof (no figure needed — memorise this):**
```
Base loop:  I_B = (V_CC − V_BE)/R_B
Collector:  I_C = β I_B = β(V_CC − V_BE)/R_B
Output:     V_CE = V_CC − I_C R_C = V_CC − β R_C (V_CC − V_BE)/R_B
```
Because **I_C ∝ β** directly and nothing in the loop feeds back to oppose a change in I_C:
- β varies 2–3× between nominally identical transistors and rises with temperature;
- V_BE falls ≈ 2 mV/°C, further raising I_B;
- I_CBO doubles roughly every 10 °C.
So the Q-point drifts (towards saturation on heating), gain changes and thermal runaway is possible. **Demonstration to write down:** using §4.4's numbers, β: 100 → 150 moved V_CE from 10.5 V to 8.25 V (I_C up 50%) with no circuit change. Contrast with emitter/voltage-divider bias, where I_C ≈ (V_B − V_BE)/R_E is essentially β-independent.

**Load line (needs R_C, R_B, V_CC from the figure):** intercepts I_C(sat) = V_CC/R_C and V_CE(cutoff) = V_CC; Q at (V_CC − βR_C(V_CC − V_BE)/R_B, β(V_CC − V_BE)/R_B).

> **⚠ Typo flag (P5/P6 only):** they print *"Take V_BE = 7 V"*. A forward-biased silicon base-emitter junction sits at ≈ 0.7 V; 7 V is impossible (and if V_CC were below 7 V the formula would return a negative I_B, i.e. cutoff). P7, P10 and P17 print 0.7 V for the identical question. Write *"V_BE = 7 V is a typo for 0.7 V"* and use 0.7 V.

---

### 4.7 Radio-amplifier stage (β_DC = 85 or 90) — High-frequency (5/15)
**As printed:** P1/P4 1(c): *"The typical gain β_DC of BC 199 transistor is 85. Find for the first stage: (i) current flowing through R2 [4], (ii) V_CE of Q1 [3]."*
P11 2(c), P13 5(c), P15 5(b), P16 Q4(d): *"The gain β_DC of TR2 is 90. Assuming V_BE = 0 for all transistors used, find current through R4 [4], V_CE of TR2 [3], draw the load line associated with TR2 [3]."*

**All resistor values are inside Figure 3 / Figure 7 / Figure 10 and were not extracted** (§6). The method, which is what is marked:
```
1. Identify the bias network on TR2's base from the figure
   (these papers use collector-feedback or divider bias).
2. With the paper's simplification V_BE = 0, the base and emitter sit at the SAME potential:
   V_E = V_B.
3. Divider bias:  V_B = V_CC · R_lower/(R_upper + R_lower)     ⟹ I_E = V_E/R_E
   Collector-feedback bias: V_CC = I_B R_B + V_BE + (I_B + I_C)R_C
                            ⟹ I_C = β(V_CC − V_BE)/(R_B + (β+1)R_C)
4. I_B = I_E/(β+1) ;  I_C = β I_B = 90 I_B  (or 85 I_B for BC199)
5. "Current through R4" = whichever branch current R4 carries
   (collector resistor ⟹ I_C ; emitter resistor ⟹ I_E ; divider leg ⟹ V_CC/(R3+R4) if I_B is neglected).
   State which one you are using — the marker needs to see the reasoning.
6. V_CE = V_CC − I_C R_C − I_E R_E
7. Load line: I_C(sat) = V_CC/(R_C + R_E) ; V_CE(cutoff) = V_CC ; plot Q at (V_CE, I_C) from step 6.
```
**Also always asked with it (free marks):** the amplifying stages are in **common-emitter** mode; several stages are cascaded because one CE stage cannot supply the total gain required (overall gain = product of stage gains), and the stages also provide impedance matching/buffering between the aerial-side detector and the loudspeaker load while keeping each stage inside its linear region to limit distortion. P11 also asks for the **biasing method used for TR2 and TR3** — read it off the figure (divider vs collector-feedback).

---

### 4.8 "β_DC of the transistor in Figure 2" (3 marks) — High-frequency (5/15)
P1/P4 1(f), P7 3(e), P8 3(e), P14 3(e), P18 1(g). **Figure-locked.** The generic route:
```
β_DC = I_C/I_B
– If the figure gives resistor values and supplies: I_B = (V_BB − V_BE)/R_B, I_C = (V_CC − V_CE)/R_C
– If it gives a meter reading (e.g. voltage across R_C): I_C = V_RC/R_C
– If it gives I_E and I_B: I_C = I_E − I_B first
```
If the recovered `200 k / 2 V / 6k / Vcc` labels belong to this figure instead of the bias figure, then β cannot be found without one measured voltage — so **check the original diagram** and note what extra quantity is printed on it.

---

### 4.9 Base current 50 µA, 5 V across R_C → β_DC — Occasional (3/15)
**As printed (P13 1g, P15 1j, P16 1i):** *"A base current of 50 µA is applied to the transistor in Figure 5, and a voltage of 5 V is dropped across R_C. Determine the β_DC of the transistor."* (3 marks; P16 adds "Take V_BE to be 0.5 V")
```
I_C = V_RC / R_C          ← R_C is in the figure
β_DC = I_C / I_B = I_C / 50 µA
```
**Illustration only, with my own assumed value:** *if* R_C = 1.0 kΩ (a very common value in this figure family — **verify it**), then I_C = 5 V/1 kΩ = 5 mA and β_DC = 5 mA/0.05 mA = **100**. Note that V_BE plays no part in β; P16 supplies it as a distractor (it would only matter if you were asked for V_B or R_B).

---

### 4.10 Rectifier numericals — High-frequency (7/15)

**Core formulas to memorise:**
| Quantity | Half-wave | Full-wave / bridge |
|---|---|---|
| V_dc (average) | V_m/π | 2V_m/π |
| I_dc | I_m/π | 2I_m/π |
| I_rms | I_m/2 | I_m/√2 |
| Ripple factor | 1.21 | 0.482 |
| Max efficiency | 40.6% | 81.2% |
| Output freq. (50 Hz input) | 50 Hz | 100 Hz |

#### (a) P17 1(c): half-wave, 15 V rms secondary, R_L = 1 kΩ, ideal diode
```
V_m = 15 × √2 = 15 × 1.41421 = 21.21 V
V_dc = V_m/π = 21.21/3.14159 = 6.752 V
(I_dc = 6.752/1000 = 6.75 mA)
```
**V_dc ≈ 6.75 V.** Sketch: input = full sine; output = positive half-cycles only, gaps at the negative halves, dashed line at 6.75 V for the average.

#### (b) P5/P6 Q5(d): *"The input to a full wave rectifier is V_s = 340 sin(100πt) and serves a load of 10 Ω. Find the current through the load."*
```
V_m = 340 V   (ω = 100π ⟹ f = 50 Hz)
I_m = 340/10 = 34 A
I_dc = 2I_m/π = 68/3.14159 = 21.65 A     (and V_dc = 2V_m/π = 216.5 V)
I_rms = I_m/√2 = 34/1.41421 = 24.04 A
```
Quote **I_dc = 21.6 A** as "the current through the load", and add I_rms as the heating-equivalent value. (34 A through 10 Ω is an unrealistically brutal circuit — say so in half a line; the numbers are the examiner's.)

#### (c) P7 1(k): same question with *V_s = 34 sin(100πt)*, load "10 Ω"
```
I_m = 34/10 = 3.4 A ; I_dc = 2 × 3.4/π = 2.165 A ; I_rms = 2.404 A
```
> ⚠ P7's load is printed as `10((` in the extraction. It is almost certainly 10 Ω (matching P5/P6), but it could be 10 kΩ — if 10 kΩ, I_dc = 2.165 mA. Check the original and state which you used.

#### (d) P8 2(c) / P14 2(d): *"A full-wave rectifier supplies a dc current of 100 mA to a load R = 20 Ω. Secondary resistance = 1 Ω. Each diode forward resistance = 0.5 Ω. Determine (i) rms value of the signal voltage across each half of the secondary, (ii) ac power input."*
```
Centre-tapped FWR:  I_dc = 2I_m/π  ⟹  I_m = π I_dc/2 = 3.14159 × 0.100/2 = 0.15708 A
Total loop resistance (one diode conducts at a time) = r_f + R_s + R_L = 0.5 + 1 + 20 = 21.5 Ω
V_m (per half-secondary) = I_m × 21.5 = 0.15708 × 21.5 = 3.3772 V
(i) V_rms = V_m/√2 = 3.3772/1.41421 = 2.388 V ≈ 2.39 V
(ii) I_rms = I_m/√2 = 0.15708/1.41421 = 0.11107 A
     P_ac = I_rms² × (r_f + R_s + R_L) = (0.11107)² × 21.5
          = 0.012337 × 21.5 = 0.2653 W ≈ 265 mW
Useful cross-check: P_dc = I_dc²R_L = (0.1)² × 20 = 0.200 W
                    η = 0.200/0.2653 = 75.4%  (< the 81.2% ideal ✓ sensible)
```

#### (e) P2 2(b)(ii): *"A bridge rectifier uses four identical diodes of forward resistance 5 Ω each. It is supplied from a transformer with an output of 20 V(rms) and secondary winding of 10 Ω. Calculate I_dc and V_dc."*
> **⚠ Data flag: no load resistance R_L is given, so the question is under-specified.** In a bridge, two diodes conduct in series each half-cycle, so the series resistance is 2r_f + R_s = 2(5) + 10 = 20 Ω, but I_m = V_m/(2r_f + R_s + R_L) cannot be evaluated without R_L.
**Write the formulas (that is where the marks are), then state your assumption:**
```
V_m = 20√2 = 28.28 V
I_m = V_m/(2r_f + R_s + R_L) ;  I_dc = 2I_m/π ;  V_dc = 2V_m/π − I_dc(2r_f + R_s)
Illustration with my own assumption R_L = 0 (current limited only by diodes + winding):
I_m = 28.28/20 = 1.414 A ;  I_dc = 2 × 1.414/π = 0.900 A
V_dc = 2(28.28)/π − 0.900 × 20 = 18.01 − 18.00 ≈ 0 V   (as expected when R_L = 0)
Illustration with my own assumption R_L = 100 Ω:
I_m = 28.28/120 = 0.2357 A ; I_dc = 0.1500 A ; V_dc = 18.01 − 0.150 × 20 = 15.0 V
```
Say in words: *"R_L is not supplied; I state my assumed value."* That secures the method marks.

#### (f) P18 2(c): *"For a centre-tapped full-wave rectifier, ac input V_in = 340 sin(20ωt + 15z), transformer ratio 1:1, find the DC power output if R_L = 50 Ω and diode forward resistance is 0.5 Ω."*
> **⚠ Two flags.** (1) "20ωt + 15z" is garbled — ω already contains the time-dependence and "z" is not a defined quantity (probably "20πt + 15°"). It does not matter: DC output depends only on the amplitude, 340 V. (2) With a **1:1** transformer and a **centre tap**, "340 V" is ambiguous: is 340 V the whole secondary (so each half = 170 V) or each half? Solve one and state the reading.
```
Reading A — 340 V is the peak across EACH half-secondary:
I_m = 340/(R_L + r_f) = 340/50.5 = 6.7327 A
I_dc = 2I_m/π = 2(6.7327)/3.14159 = 4.2846 A
P_dc = I_dc² R_L = (4.2846)² × 50 = 18.358 × 50 = 917.9 W

Reading B — 340 V is the total secondary, each half = 170 V peak:
I_m = 170/50.5 = 3.3663 A ; I_dc = 2.1423 A
P_dc = (2.1423)² × 50 = 4.5895 × 50 = 229.5 W
```
Present Reading A (the more literal one) and note Reading B in a line.

#### (g) P9/P12 1(b): *"What is the average value of the half-wave rectified voltage in Figure 1?"* (3 marks)
**Figure-locked** — you need V_p (or V_rms) off the waveform. Method: V_avg = V_p/π = 0.318 V_p; if the figure shows V_rms instead, V_p = √2 V_rms first. Write both lines and substitute whatever the figure prints.

---

### 4.11 Voltage multiplier — capacitor voltages / V_AB — High-frequency (7/15)
**As printed:** P1/P4 2(c): *"In Figure 3, V_in = 10 Volts. Name the circuit / explain operation / find voltage across AB."* · P5/P6 1(g), P17 1(j): *"Give the name of the circuit / determine the voltages in each capacitor."* · P11 3(c), P16 1(g): *"V_in = 10 V … find voltage across the four capacitors."* · P10 1(f): *"V_in = 12 Volts … find voltage across AB if V_m = 340 V."* · P7 3(d): *"explain the operation of a voltage tripler."*

**Standard cascade (Cockcroft–Walton) results — learn the pattern, then read the topology off the figure:**
```
Let V_m = peak of the input.  (If the paper's stated V_in is an rms value, V_m = √2 V_in.)
Half-wave doubler:      C1 charges to V_m  ; C2 charges to 2V_m  ; V_out = 2V_m
Tripler:                C1 = V_m ; C2 = 2V_m ; C3 = 2V_m ; V_out = 3V_m (taken across C1 + C3)
Quadrupler (4 caps):    C1 = V_m ; C2 = 2V_m ; C3 = 2V_m ; C4 = 2V_m ; V_out = 4V_m (across C2 + C4)
```
**Worked with the papers' numbers:**
- V_in = 10 V treated as **peak**: doubler output 20 V; tripler 30 V; quadrupler 40 V (capacitors 10, 20, 20, 20 V).
- V_in = 10 V treated as **rms** (V_m = 14.14 V): capacitors 14.1, 28.3, 28.3, 28.3 V; quadrupler output 56.6 V.
State which reading you used — the papers never say "peak" or "rms".

> **⚠ Internal inconsistency in P10 1(f):** it says *"V_in = 12 Volts"* and then *"Find voltage across AB **if V_m = 340 V**."* These cannot both describe the same source. Handle it by taking V_m = 340 V as the peak actually to be used (it is the value the sub-question hands you), so V_AB = 2 × 340 = **680 V** for a doubler or 4 × 340 = **1360 V** for a quadrupler — and say explicitly *"the stated V_in = 12 V is inconsistent with V_m = 340 V; I use V_m = 340 V as instructed, and the multiplication factor depends on the topology in Figure 2."*

**Operation (for the 2–4 mark "explain" part):** on the first half-cycle D1 conducts and charges C1 to V_m through the source; on the reverse half-cycle D1 blocks while the source and the charged C1 are in series, so D2 conducts and charges C2 to 2V_m. Each further diode–capacitor pair repeats the trick, pumping charge one stage along per half-cycle, so the DC output is a whole multiple of V_m. Costs: no transformer needed, but poor regulation (output sags badly with load) and each capacitor must be rated for at least 2V_m.

---

### 4.12 Zener voltage regulator, "input 30 V DC" — High-frequency (4/15)
**As printed (P5/P6 1e, P7 1e, P10 4f, P11 5a):** *"Figure 2 is a voltage regulator. (i) Which element dictates the maximum level of source voltage? (ii) Assume the input is 30 volts DC. Estimate the output. (iii) Explain the operation of the circuit."*

- **(i)** The **series (dropping) resistor R_S together with the Zener's maximum power rating P_Z(max)**: since I_Z = (V_in − V_Z)/R_S − I_L, raising V_in raises I_Z until P_Z = V_Z I_Z hits P_Z(max). So the highest safe V_in is set by R_S sized against the Zener's power/current rating. (If the marker wants one word, answer **the Zener diode** — its P_Z(max)/I_ZM.)
- **(ii)** Output ≈ **V_Z**, the Zener's breakdown voltage as labelled in the figure (e.g. if the figure shows a 10 V Zener, V_out = 10 V regardless of the 30 V input; the surplus 20 V is dropped across R_S). **Figure-locked for the exact number — read V_Z off the diagram.**
- **(iii) Operation (3 marks):** the Zener is connected in **shunt** across the load, reverse-biased beyond its breakdown knee, with R_S in series with the supply. On the steep breakdown portion of its characteristic a large change in Zener current produces almost no change in Zener voltage, so the load sits at a nearly constant V_Z. If V_in rises, the extra voltage appears across R_S and the Zener simply draws more current; if the load current rises, the Zener gives up current to compensate, keeping I_S = I_Z + I_L (and hence the drop across R_S) roughly constant. Design constraints: V_in > V_Z always, and I_Z must stay between I_ZK (knee) and I_ZM (maximum).

**Related numeric (P3 3c, figure-locked):** for a shunt regulator, V_out = V_Z; V_RS = V_in − V_Z; I_L = V_Z/R_L; I_S = V_RS/R_S; I_Z = I_S − I_L.

---

### 4.13 Voltage-divider bias — full worked template — High-frequency (6/15)
**As printed (P3 5b, P11 2b, P13 5b, P15 5a, P18 5e):** *"Draw its equivalent circuit / find the equivalent base bias voltage and base bias resistor / estimate I_C and V_CE."*

**Method (Thévenin at the base):**
```
V_B(eq) = V_TH = V_CC · R2/(R1 + R2)
R_B(eq) = R_TH = R1R2/(R1 + R2)
Exact:  I_B = (V_TH − V_BE)/(R_TH + (β+1)R_E)   ;  I_C = βI_B
Fast approximation (valid when R_TH ≪ βR_E, i.e. β R_E > 10 R2):
        V_E = V_TH − V_BE  ;  I_E ≈ V_E/R_E  ;  I_C ≈ I_E
        V_CE = V_CC − I_C R_C − I_E R_E
```
**Why divider bias is preferred (the 1-mark opener):** I_C is set almost entirely by V_TH, V_BE and R_E — it barely depends on β — so the Q-point is stable against transistor spread and temperature (R_E provides negative feedback: I_C ↑ → V_E ↑ → V_BE ↓ → I_B ↓).
*(R1, R2, R_C, R_E are in the figures — §6.)*

#### Fully-numeric relative from P2 3(b)(ii) — the only bias question with **all** values printed in text. Use it as your practice template.
Given R1 = 3 kΩ (collector), R2 = 500 Ω (emitter), R3 = 200 kΩ (base), β = 100, V_BE = 0.7 V, V_bb = 5 V, V_CC = 10 V:
```
Base loop:  V_bb = I_B R3 + V_BE + I_E R2,  with I_E = (β+1)I_B = 101 I_B
5 − 0.7 = I_B(200,000 + 101 × 500) = I_B(200,000 + 50,500) = I_B(250,500)
I_B = 4.3/250,500 = 1.7166e−5 A = 17.17 µA
I_C = 100 × 17.17 µA = 1.7166 mA
I_E = I_C + I_B = 1.7166 + 0.0172 = 1.7338 mA

V_C = V_CC − I_C R1 = 10 − (1.7166e−3 × 3000) = 10 − 5.150 = 4.850 V
V_E = I_E R2 = 1.7338e−3 × 500 = 0.867 V
V_B = V_E + V_BE = 0.867 + 0.700 = 1.567 V
V_CB = V_C − V_B = 4.850 − 1.567 = 3.28 V
V_CE = V_C − V_E = 4.850 − 0.867 = 3.98 V

Load line: I_C(sat) = V_CC/(R1 + R2) = 10/3500 = 2.857 mA ; V_CE(cutoff) = 10 V
Q-point ≈ (3.98 V, 1.72 mA)
```

---

### 4.14 P9/P12 design question: find R_B and R_L (1d, 6 marks)
**As printed:** *"Suppose, for the circuit below, we want the following biasing condition: I_C = 10 mA and V_CE = 5 V. Find R_B and R_L (use β = 90, V_BE = 0.6 V)."*
```
I_B = I_C/β = 10 mA/90 = 0.1111 mA = 111.1 µA
R_L (collector resistor) = (V_CC − V_CE)/I_C
R_B                     = (V_CC − V_BE)/I_B
```
> **⚠ Missing datum: V_CC is not printed in the text** — it is labelled on the circuit diagram. Write the two formulas above (they carry most of the marks), then substitute the figure's V_CC.
**Illustration with my own assumed V_CC = 10 V (my substitution, not the paper's):**
```
R_L = (10 − 5)/10 mA = 5/0.010 = 500 Ω
R_B = (10 − 0.6)/0.1111 mA = 9.4/1.1111e−4 = 84,600 Ω ≈ 84.6 kΩ
```

### 4.15 P9/P12 1(e): β_DC and I_E for "I_B = 50 mA, I_C = 3.65 mA" (5 marks)
```
As literally printed:  β_DC = I_C/I_B = 3.65/50 = 0.073 ;  I_E = 3.65 + 50 = 53.65 mA
```
> **⚠ Typo flag: I_B = 50 mA is impossible here** — it would give β < 1, i.e. the device would attenuate rather than amplify, and no BJT operates with base current 14× its collector current. The intended value is clearly **50 µA** (the same 50 µA that appears in P13/P15/P16).
```
With I_B = 50 µA = 0.050 mA:
β_DC = 3.65/0.050 = 73
I_E  = I_C + I_B = 3.65 + 0.05 = 3.70 mA
```
Hand in **β = 73, I_E = 3.70 mA** with the one-line justification; that is what a method-marking scheme rewards.

### 4.16 P9/P12 Q3(a): I_B, I_C, I_E, V_BE, V_CE, V_CB with β_DC = 150 (10 marks)
Figure-locked (the paper says "the circuit of Figure 4–9" — a textbook figure that did not extract). Method, in order:
```
1. V_BE = 0.7 V (Si) — state it as an assumption if the figure doesn't print it
2. I_B = (V_BB − V_BE)/R_B          [add (β+1)R_E in the denominator if an emitter resistor is present]
3. I_C = β_DC I_B = 150 I_B
4. I_E = I_C + I_B = 151 I_B
5. V_CE = V_CC − I_C R_C − I_E R_E
6. V_CB = V_CE − V_BE
```
Rehearse it on §4.13's numbers with β swapped to 150 so the sequence is automatic.

### 4.17 P11 1(h): *"In Figure 2, R_B = 100 k, V_BE = 0.6 V and β_DC = 100. Show that saturation current and cutoff voltages are as indicated on the graph."* (4 marks)
```
I_B      = (V_CC − V_BE)/R_B = (V_CC − 0.6)/100,000
I_C      = β_DC I_B
I_C(sat) = V_CC/R_C          ← saturation current shown on the graph's vertical axis
V_CE(cutoff) = V_CC          ← cutoff voltage shown on the horizontal axis
```
Then verify numerically against the graph intercepts. **V_CC and R_C are in the figure** — §6.

### 4.18 JFET numerics — Occasional (2–3/15)
**Shockley's square law:** I_D = I_DSS (1 − V_GS/V_GS(off))²

**(a) P5/P6 Q5(b): 2N5459 with I_DSS = 9 mA, V_GS(off) = −8 V. Find I_D at V_GS = 0, −1, −4 V.**
```
V_GS = 0 :   I_D = 9(1 − 0)²                = 9.00 mA
V_GS = −1 V: (1 − (−1)/(−8)) = 1 − 0.125 = 0.875 ; 0.875² = 0.765625
             I_D = 9 × 0.765625             = 6.89 mA
V_GS = −4 V: (1 − 0.5) = 0.5 ; 0.5² = 0.25
             I_D = 9 × 0.25                 = 2.25 mA
```
**(b) P8 Q4(d): gate-biased JFET, V_GG = −5 V, V_GS(off) = −7 V, I_DSS = 9 mA, V_DD = 5 V, R_D = 500 Ω. Find the Q-point.**
```
Gate bias ⟹ V_GS = V_GG = −5 V
(1 − (−5)/(−7)) = 1 − 0.71429 = 0.28571 ; squared = 0.081633
I_D = 9 × 0.081633 = 0.7347 mA
V_DS = V_DD − I_D R_D = 5 − (0.7347e−3 × 500) = 5 − 0.3673 = 4.633 V
Q-point = (V_DS = 4.63 V, I_D = 0.735 mA)
```
**(c) P1/P4 5(b), P5/P6 Q5(a), P17 Q5: transfer curve for I_DSS = 12 mA, V_P = 6 V** (i.e. V_GS(off) = −6 V). Tabulate and plot:
```
V_GS =  0 V  → I_D = 12(1−0)²        = 12.00 mA
V_GS = −1 V  → 12(1−1/6)² = 12(0.8333)² = 12 × 0.69444 = 8.33 mA
V_GS = −2 V  → 12(0.66667)² = 12 × 0.44444 = 5.33 mA
V_GS = −3 V  → 12(0.5)²    = 12 × 0.25    = 3.00 mA
V_GS = −4 V  → 12(0.33333)² = 12 × 0.11111 = 1.33 mA
V_GS = −5 V  → 12(0.16667)² = 12 × 0.02778 = 0.33 mA
V_GS = −6 V  → 0 mA (pinch-off / cutoff)
```
Draw the parabola from (0, 12 mA) to (−6 V, 0), plus the self-bias circuit (drain to +V_DD via R_D, gate to ground via R_G, source to ground via R_S) or the fixed-gate-bias version.

### 4.19 P3 1(e): resistance of an n-type silicon bar (4 marks) — Rare but fully solvable
*"An n-type Si bar 0.1 cm long, 100 µm² cross-section, majority carrier concentration 5 × 10¹⁸ /cm³, carrier mobility 0.132 m/V-s at 300 K, q = 1.6 × 10⁻¹⁹ C. Find the resistance."*
```
Convert to SI:
  n = 5e18 cm⁻³ = 5e18 × 1e6 m⁻³ = 5e24 m⁻³
  L = 0.1 cm = 1e−3 m
  A = 100 µm² = 100 × (1e−6 m)² = 1e−10 m²
σ = n q µ_n = 5e24 × 1.6e−19 × 0.132 = (8.0e5) × 0.132 = 1.056e5 S/m
R = L/(σA) = 1e−3 / (1.056e5 × 1e−10) = 1e−3 / 1.056e−5 = 94.7 Ω
```
**R ≈ 94.7 Ω.** (Note the paper writes mobility units as "m/V-s"; mobility is m²/V·s — a units typo, not a numerical problem.)

### 4.20 P3 2(d): conductivity and resistivity of intrinsic silicon (4 marks) — Rare but fully solvable
*"Calculate σ and ρ of intrinsic Si with hole mobility µ_p = 0.055 m²/Vs and µ_p = 0.145 m²/Vs [sic]. n_i = 1.5625 × 10¹⁶ /m³."*
> **⚠ Typo flag:** both mobilities are labelled "µ_p". The second must be the **electron** mobility µ_n = 0.145 m²/Vs (electrons are always more mobile than holes in Si). Say so, then:
```
σ = n_i q (µ_n + µ_p) = 1.5625e16 × 1.602e−19 × (0.145 + 0.055)
  = 1.5625e16 × 1.602e−19 = 2.5031e−3 ;  × 0.200 = 5.006e−4 S/m
ρ = 1/σ = 1/5.006e−4 = 1997 Ω·m
```
**σ ≈ 5.0 × 10⁻⁴ S/m, ρ ≈ 2.0 × 10³ Ω·m.** (With the rounder q = 1.6 × 10⁻¹⁹ C you get exactly 5.0 × 10⁻⁴ S/m and 2000 Ω·m — evidence that these were the intended numbers.)

**Derivation to precede it (6 marks, P3 2b–2c):**
```
Drift current density: J = J_n + J_p = q(n µ_n + p µ_p)E ⟹ σ = q(n µ_n + p µ_p)
Intrinsic: n = p = n_i          ⟹ σ_i = q n_i (µ_n + µ_p)
p-type:    p ≈ N_A ≫ n         ⟹ σ_p ≈ q N_A µ_p
n-type:    n ≈ N_D ≫ p         ⟹ σ_n ≈ q N_D µ_n
```

### 4.21 P17 Q4(c): which materials are excited by a 400 nm photon? (5 marks) — Rare but fully solvable
Table as printed: Si 1.12 eV, GaP 2.26 eV, GaN 3.40 eV. Given h = 6.62 × 10⁻³⁴ Js, "1 eV = 1.602 × 10⁻¹⁹ C".
> **⚠ Flags:** (i) the paper writes 1 eV = 1.602 × 10⁻¹⁹ **C** — the unit should be **J** (coulombs are charge, not energy); (ii) the speed of light is not supplied, so I use c = 3.00 × 10⁸ m/s and say so.
```
E = hc/λ = (6.62e−34 × 3.00e8)/(400e−9) = 1.986e−25/4.00e−7 = 4.965e−19 J
E in eV = 4.965e−19 / 1.602e−19 = 3.10 eV
Excitation occurs when E_photon ≥ E_G:
  Si  (1.12 eV): 3.10 > 1.12 ⟹ YES, excited
  GaP (2.26 eV): 3.10 > 2.26 ⟹ YES, excited
  GaN (3.40 eV): 3.10 < 3.40 ⟹ NO, photon is transparent to GaN
```
**Answer: Si and GaP are excited; GaN is not** (its bandgap exceeds the photon energy, so it cannot absorb the 400 nm photon by band-to-band excitation).

### 4.22 P2 4(b): closed-loop gain with negative feedback (2 marks) — Occasional
```
A_f = A/(1 + Aβ) = 100/(1 + 100 × 0.1) = 100/11 = 9.09
```
Derivation for the 6 marks: V_in' = V_in − βV_out; V_out = A V_in' = A(V_in − βV_out) ⟹ V_out(1 + Aβ) = A V_in ⟹ **A_f = A/(1+Aβ)**, which for Aβ ≫ 1 tends to 1/β — i.e. the gain is fixed by the passive feedback network, not by the (drifting) intrinsic gain A.

### 4.23 P8/P14 Q5(d): saturation design — figure-locked but memorise the sequence
*"Assume V_CE(sat) = 0 V. (i) Determine I_C(sat). (ii) What value of I_B produces saturation? (iii) What minimum V_IN is necessary for saturation?"*
```
(i)  I_C(sat) = (V_CC − V_CE(sat))/R_C = V_CC/R_C
(ii) I_B(min) = I_C(sat)/β_DC
(iii) V_IN(min) = I_B(min) R_B + V_BE
```
All three need V_CC, R_C, R_B, β from the figure (§6).

---

## 5. Model theory / short-answer answers (depth scaled to the printed marks)

Mark-scaling rule used throughout: **1–2 marks = one or two defining sentences; 3–4 marks = definition + mechanism + one example or labelled sketch; 5–6 marks = full mechanism with structure, consequence and an applied detail; 9–12 marks = structured answer with headings/diagram + numbered points.**

### 5.1 Depletion layer / barrier potential formation — GUARANTEED (11/15; 3–5 marks)
**(3–4 mark version):** "When p- and n-type materials are joined, the steep concentration gradients drive **diffusion**: holes cross from p into n and electrons from n into p, recombining with the majority carriers they meet. Near the junction the free carriers are therefore removed, leaving the **fixed, uncompensated dopant ions** — negative acceptor ions on the p side, positive donor ions on the n side. This carrier-free region is the **depletion layer**. The exposed ion charge sets up an internal electric field directed from n to p, which opposes further majority-carrier diffusion. Diffusion continues until the drift caused by this field exactly balances it; the equilibrium potential difference across the layer is the **barrier (built-in) potential**, ≈ 0.7 V for Si and ≈ 0.3 V for Ge at room temperature."
**Add for 5 marks (P17 asks for forward/reverse behaviour too):** "Under **forward bias** the applied polarity opposes the built-in field, narrowing the depletion layer and lowering the barrier, so majority carriers flood across and the current rises exponentially once V exceeds the threshold. Under **reverse bias** the applied field adds to the built-in field, widening the depletion layer and raising the barrier; only thermally generated minority carriers cross, giving the tiny, almost voltage-independent reverse saturation current I_S — until breakdown."
**If asked (P13/P15) about the barrier's effect on mobility and how it is overcome (2 marks):** "The barrier field opposes majority-carrier movement across the junction, so no useful current flows for applied voltages below it; it is overcome by forward-biasing the junction with an external voltage greater than the barrier potential (≈ 0.7 V for Si), which collapses the barrier and the depletion width."

### 5.2 Doping to obtain p-type / structure of semiconductors — GUARANTEED (12/15; 2–6 marks)
**(2–3 mark version):** "Start from pure (intrinsic) silicon and add a **trivalent (Group III) impurity** such as boron, gallium, indium or aluminium. Each impurity atom substitutes for a Si atom but brings only three valence electrons, so one covalent bond is left incomplete — a **hole**. These impurities are called **acceptors**, and the doped crystal, in which holes are the majority carriers, is **p-type**."
**(6 mark version, and the answer for "starting with a 2D crystal structure of pure silicon, illustrate how p-type is formed"):** "Silicon is tetravalent: every atom shares its four valence electrons with four neighbours in a covalent tetrahedral lattice, so at 0 K the valence band is full, the conduction band empty and the crystal is an insulator. At room temperature a small number of bonds break thermally, creating equal numbers of free electrons and holes (n = p = n_i) — intrinsic conduction, which is far too weak and too temperature-dependent to be useful.
Doping fixes this. A trivalent atom (e.g. **boron**) replaces a silicon atom in the lattice; three of its bonds complete normally, the fourth lacks an electron. **Draw this: a 2-D grid of Si atoms each with four bond lines, and one B atom whose fourth bond position is drawn as an empty circle — the hole.** Very little energy is needed for a neighbouring valence electron to hop into that vacancy, which is equivalent to the hole moving the other way; the acceptor atom then becomes a **fixed negative ion**. Because each acceptor donates one mobile hole without adding a free electron, **p ≫ n**: holes are majority carriers, electrons minority carriers, and the Fermi level shifts down toward the valence band. The crystal stays electrically **neutral** overall — the immobile negative acceptor ions balance the mobile positive holes. Industrially the doping is done by **diffusion** (heating the wafer in a dopant-rich atmosphere), **ion implantation** (accelerating dopant ions into the surface, then annealing) or **alloying/epitaxial growth**."

### 5.3 Band gap and material classification — GUARANTEED (10/15; 1 + 3 + 6 marks)
**Define (1 mark):** "The band gap E_G is the energy separation between the top of the valence band and the bottom of the conduction band — the minimum energy an electron must gain to become free to conduct."
**Classification (6 marks — P1/P4 1d, P11 1a):**
| Class | Band structure | Typical E_G | Conduction |
|---|---|---|---|
| **Conductor** (e.g. Cu) | Valence and conduction bands **overlap** / band partly filled | ≈ 0 | Huge free-electron population; resistance rises with T (lattice scattering) |
| **Semiconductor** (Si 1.12 eV, Ge 0.67 eV) | Small forbidden gap | ~0.2–3 eV | Insulating at 0 K; thermal/optical excitation across the gap gives carriers, so conductivity rises with T (negative temperature coefficient of resistance) and can be engineered by doping |
| **Insulator** (e.g. diamond ≈ 5.5 eV, wood) | Large forbidden gap | > ~4–5 eV | Thermal energy at 300 K (kT ≈ 0.026 eV) is far too small to promote electrons; essentially no conduction |
**Labelling Figure 1's three band diagrams (3 marks):** overlapping bands → conductor; narrow gap → semiconductor; wide gap → insulator.
**"Formation of energy bands in solids" (3 marks, P11 1d):** "In an isolated atom electrons occupy sharp discrete levels. When N atoms are brought into a crystal, the Pauli principle forbids identical states, so each atomic level splits into N very closely spaced levels; with N ~ 10²³ the levels merge into quasi-continuous **energy bands** separated by **forbidden gaps**. The band from the outermost occupied atomic level is the valence band and the next one up the conduction band."

### 5.4 Temperature behaviour: metals vs semiconductors — GUARANTEED (8/15; 1–2 marks)
"In a **metal** the carrier concentration is fixed and enormous; heating only increases lattice vibrations, which scatter electrons more strongly, reducing mobility — so resistance **rises** with temperature (positive temperature coefficient). In a **semiconductor** the carrier concentration is tiny and thermally generated: heating breaks many more covalent bonds, and the exponential increase in electron–hole pairs overwhelms the modest fall in mobility — so conductivity **rises** and resistance **falls** with temperature, i.e. a **negative temperature coefficient of resistance**."
**Corollary asked in P15/P17: "semiconductors are insulators at 0 K but conduct above it"** — at 0 K the valence band is completely full and the conduction band completely empty, so there are no free carriers; above 0 K thermal energy promotes some electrons across the narrow gap, creating mobile electron–hole pairs.

### 5.5 BJT operating regions + bias conditions — GUARANTEED (11/15; 2 marks each, up to 12 marks total)
| Region | B–E junction | B–C junction | Behaviour on the CE characteristics |
|---|---|---|---|
| **Cutoff** | Reverse-biased (or V_BE ≈ 0) | Reverse-biased | I_B ≈ 0, I_C ≈ I_CEO ≈ 0, V_CE ≈ V_CC — device OFF, open switch; the flat region hugging the horizontal axis |
| **Active (linear)** | **Forward**-biased | **Reverse**-biased | I_C = β I_B, nearly independent of V_CE — the flat, evenly-spaced horizontal curves; used for amplification |
| **Saturation** | Forward-biased | **Forward**-biased | I_C ≈ I_C(sat) = (V_CC − V_CE(sat))/R_C, V_CE small (≈ 0.2 V) — device fully ON, closed switch; the steeply rising knee at low V_CE |
| **Breakdown** | Forward-biased | Reverse-biased **beyond BV_CEO** | I_C rises abruptly at large V_CE (avalanche multiplication); destructive — always operate below it |
"**Sketch:** I_C on the vertical axis against V_CE on the horizontal, a family of curves for increasing I_B; label the near-vertical knee 'saturation', the flat plateau 'active', the bottom curve region 'cutoff', and the runaway at the far right 'breakdown'."
**Transistor as a switch (2 marks):** driven between cutoff (open, V_out = V_CC) and saturation (closed, V_out ≈ 0) by making I_B either zero or ≥ I_C(sat)/β; it never dwells in the active region, so dissipation is low in both states. This is the basis of logic gates and relay/lamp drivers.

### 5.6 FET vs BJT — GUARANTEED (10/15; 2–4 marks)
Pick as many as the marks require:
1. **BJT is current-controlled** (I_B controls I_C); **FET is voltage-controlled** (V_GS controls I_D).
2. **Input impedance:** BJT low (forward-biased junction draws base current); FET very high (reverse-biased or insulated gate draws almost no current) — so FETs do not load the previous stage.
3. **Carriers:** BJT is **bipolar** (electrons *and* holes); FET is **unipolar** (majority carriers only).
4. **Noise:** FETs are quieter — no junction-crossing recombination noise; preferred in front-end/low-level stages.
5. **Thermal stability:** FET drain current has a negative temperature coefficient, so paralleled FETs share current and thermal runaway is unlikely; BJTs are prone to runaway and need emitter degeneration.
6. **Size/integration:** FETs occupy less die area and use a simpler process → the basis of VLSI/CMOS.
7. **Speed:** BJTs switch faster in this course's convention (charge storage in the FET's gate capacitance slows it), which is why P1/P4, P7, P8, P11, P14 and P18 all ask *"why is the BJT considered slower in switching than the FET"* — **note the papers phrase it the other way round**, so answer them on their own terms: *the BJT's switching is limited by minority-carrier storage in the base (storage/recovery time), which must be swept out before it can turn off, whereas the FET has no minority-carrier storage and only its gate capacitance to charge.*
8. **Gain/linearity:** BJT gives higher transconductance and voltage gain for a given current; the FET's square-law transfer curve makes it better as a variable resistor/mixer.
**"Two disadvantages of BJTs compared to FETs" (P8/P14/P18, 4 marks):** low input impedance (loads the source and needs bias current), higher noise, thermal-runaway risk, and offset/leakage from minority-carrier storage limiting switching speed.
**"Why is a JFET a unipolar device?" (1 mark):** conduction uses only one carrier type — the majority carriers already present in the channel; no injected minority carriers and no pn junction is crossed by the drain current.

### 5.7 JFET operation and characteristics — GUARANTEED (12/15; 3–6 marks)
**How the gate voltage controls the current (5–6 marks, P8, P16, P13, P5/P6):** "In an n-channel JFET a bar of n-type silicon (source at one end, drain at the other) has p-type gate regions diffused into its sides. The **gate–channel junctions are always reverse-biased** (V_GS ≤ 0 for n-channel), so their depletion regions extend into the channel and no gate current flows. Making V_GS more negative widens these depletion regions, **narrowing the conducting channel** and reducing I_D; at V_GS = V_GS(off) (= −V_P) the depletion regions meet, the channel is pinched right off and I_D ≈ 0. The FET is therefore a voltage-controlled resistance/current source, obeying I_D = I_DSS(1 − V_GS/V_GS(off))²."
**Output (drain) characteristics — regions to label (3–8 marks):**
- **Ohmic/linear region:** small V_DS; the channel behaves as a voltage-controlled resistor and I_D rises almost linearly with V_DS.
- **Pinch-off point, V_P:** the value of V_DS at which the channel just pinches at the drain end (with V_GS = 0).
- **Saturation/active (constant-current) region:** beyond V_P, I_D is nearly flat and depends only on V_GS; **I_DSS** is the drain current at V_GS = 0 in this region — the maximum drain current.
- **Breakdown region:** at large V_DS the reverse-biased gate–channel junction avalanches and I_D shoots up (destructive).
**Depletion vs enhancement MOSFET (2 marks, P8/P10):** a **depletion-mode** MOSFET has a physically implanted channel, conducts at V_GS = 0 and can be operated with either polarity of V_GS (negative depletes, positive enhances); an **enhancement-mode** MOSFET has no channel at V_GS = 0 and conducts only once V_GS exceeds a positive threshold V_T that induces (enhances) an inversion channel. **Two advantages of MOSFETs over BJTs (P17):** near-infinite input impedance (voltage-driven, negligible gate current, so minimal drive power) and excellent scalability/packing density plus no thermal-runaway tendency.

### 5.8 Diode I/V characteristics + the lab experiment — GUARANTEED (11/15; 2–9 marks)
**Sketch (2 marks):** current on the vertical axis, voltage on the horizontal. Forward quadrant: negligible current until the **threshold/knee** (≈ 0.7 V Si, ≈ 0.3 V Ge), then a steeply rising, almost vertical exponential. Reverse quadrant: a tiny constant reverse saturation current (µA/nA scale — use a magnified scale) until the **breakdown voltage**, where the current increases abruptly and negatively.
**Threshold voltage (1–2 marks):** the forward voltage at which the barrier potential is effectively overcome and appreciable forward conduction begins (≈ 0.7 V for Si, 0.3 V for Ge).
**Breakdown voltage (1–2 marks):** the reverse voltage at which the reverse current suddenly increases by orders of magnitude, by Zener tunnelling (thin, heavily doped junctions, < ~5 V) or avalanche multiplication (wider junctions); destructive in an ordinary rectifier diode, but the deliberate operating region of a Zener.
**Si vs Ge comparison (5 marks, P2 2a):** Si has the larger knee voltage (0.7 V vs 0.3 V) but a **much smaller** reverse saturation current (nA vs µA), a higher breakdown voltage and a higher maximum operating temperature (~175 °C vs ~85 °C); Ge conducts at lower forward voltage, so it is preferred in small-signal detection where the 0.3 V drop matters.
**Experiment (6–9 marks — write it as a procedure):**
1. **Circuit:** DC supply → rheostat/potentiometer → **ammeter (mA) in series** with the diode → diode → back to supply; a **voltmeter across the diode**. Include a current-limiting resistor.
2. **Forward run:** connect the diode's anode to +ve. Increase the supply in small steps; at each step record V_F (voltmeter) and I_F (mA). Take fine steps around 0.5–0.8 V, where the knee is.
3. **Reverse run:** reverse the diode (or the supply). Replace the mA meter with a **µA meter** (reverse currents are minute). Increase reverse voltage in steps and record V_R and I_R, staying below the rated breakdown unless the point of the experiment is to find it.
4. **Plot** I against V on a single set of axes, using a **compressed current scale for the reverse quadrant**.
5. **Deduce:** the knee/threshold voltage from the forward intercept, the static resistance V/I and the dynamic resistance ΔV/ΔI at a chosen point, the reverse saturation current, and the breakdown voltage.
6. **Precautions:** never exceed the diode's maximum forward current or reverse voltage; always include the series resistor; allow readings to settle to avoid self-heating errors.
**Zener version (5 marks, P7/P8/P14):** plot only the reverse quadrant with the Zener reverse-connected in series with a resistor; increase V_R in steps recording I_Z. The curve stays flat at a few µA and then bends sharply; the **breakdown voltage V_Z is read as the voltage at the knee (conventionally at the specified test current I_ZT), i.e. the voltage at which the characteristic becomes almost vertical** — beyond it, large changes in I_Z produce almost no change in V, which is exactly why it regulates.

### 5.9 Rectifiers — High-frequency (7/15 theory + 7/15 numerics)
**Half-wave operation (5–6 marks):** "A single diode is in series with the load across the transformer secondary. During the half-cycle that forward-biases the diode it conducts and the load sees (almost) the whole input; during the opposite half-cycle the diode is reverse-biased, blocks, and the load voltage is zero. The output is therefore a train of unidirectional half sine pulses at the input frequency: V_dc = V_m/π, ripple factor 1.21, maximum efficiency 40.6%."
**Bridge full-wave operation (6 marks):** "Four diodes in a bridge; the load sits across one diagonal, the secondary across the other. On the positive half-cycle D1 and D3 conduct in series with the load; on the negative half-cycle D2 and D4 conduct — but the current is routed through the load in the **same direction** both times. Both half-cycles are therefore used: the output is a run of positive humps at **twice** the input frequency, V_dc = 2V_m/π, ripple 0.482, maximum efficiency 81.2%. Two diodes are always in series with the load, so the diode drop is 2 × 0.7 V."
**Two advantages of the bridge over the centre-tapped full-wave (2–4 marks):** (i) no centre-tapped transformer is needed — a cheaper, smaller, simpler transformer, and the full secondary voltage is used, so V_dc is twice that of a centre-tapped design with the same secondary; (ii) the peak inverse voltage on each diode is only V_m instead of 2V_m, so cheaper, lower-rated diodes suffice.
**Filter capacitor (2 + 2 marks, P2 2b iii):** "Connect C across the load. It charges to ≈ V_m on each peak and then discharges slowly through R_L (time constant R_LC ≫ T) between peaks, so the output becomes a nearly steady DC with a small saw-tooth **ripple**. Larger C or larger R_L → smaller ripple; the diodes now conduct only in short high-current bursts near the peaks."

### 5.10 Excitation mechanisms / ways of increasing current — High-frequency (5/15; 3–6 marks)
1. **Thermal excitation:** lattice vibrations at T > 0 K supply ≥ E_G to valence electrons, breaking covalent bonds and generating electron–hole pairs; the population rises roughly exponentially with T.
2. **Optical (photo) excitation:** an incident photon with hν ≥ E_G is absorbed and lifts an electron across the gap, creating a pair — the basis of photodiodes, phototransistors and solar cells (see the 400 nm calculation in §4.21).
3. **Electrical-field excitation:** a strong applied field accelerates a carrier until its kinetic energy exceeds E_G; colliding with the lattice it ionises a bond (**impact ionisation**), and the resulting carriers repeat the process — avalanche multiplication. Very thin, heavily doped junctions additionally allow direct **Zener tunnelling** through the barrier.
*(For P9/P12's "three basic ways of increasing current flow in a semiconductor", the same three plus **doping** — adding donors/acceptors to raise the majority-carrier concentration — is the expected answer.)*

### 5.11 Donors, acceptors, and semiconductor classes — GUARANTEED (8/15) / High-frequency (4/15)
- **Donor impurities (pentavalent, Group V) — any two:** phosphorus, arsenic, antimony, bismuth. "Each has five valence electrons; four complete the covalent bonds and the fifth is loosely bound and easily freed, so the atom **donates** a free electron and becomes a fixed positive ion → n-type."
- **Acceptor impurities (trivalent, Group III) — any two:** boron, aluminium, gallium, indium. "**Why 'acceptors'?** Each has only three valence electrons, leaving one bond incomplete; the vacancy readily **accepts** an electron from a neighbouring bond, so the atom becomes a fixed negative ion and a mobile hole is created → p-type."
- **Elemental semiconductors:** silicon, germanium (also selenium, tellurium).
- **Binary (compound) semiconductors:** gallium arsenide (GaAs), gallium phosphide (GaP), indium phosphide (InP), gallium nitride (GaN), cadmium sulphide (CdS).
- **Oxide semiconductors:** zinc oxide (ZnO), tin dioxide (SnO₂), indium tin oxide (ITO), titanium dioxide (TiO₂), cuprous oxide (Cu₂O).
- **Ternary semiconductors:** aluminium gallium arsenide (AlGaAs), indium gallium arsenide (InGaAs), gallium arsenide phosphide (GaAsP), copper indium selenide (CuInSe₂).
- **Minority-carrier origin (1 mark):** thermal generation of electron–hole pairs in the doped crystal (plus unavoidable residual/compensating impurities) — minority carriers are the thermally created carriers of the type opposite to the doping.
- **"Hole" (2 marks):** a vacancy in a covalent bond / an empty state in the valence band. It is treated as a **positive** carrier because an adjacent valence electron moving into the vacancy shifts the vacancy in the opposite direction, so the vacancy migrates like a particle of charge +q under an applied field.
- **Intrinsic vs extrinsic (2 marks):** intrinsic = chemically pure, n = p = n_i, conductivity purely thermal; extrinsic = deliberately doped, one carrier type dominates, conductivity set mainly by the doping level and far less temperature-sensitive.

### 5.12 LED, Zener, clamper, diode applications — High-frequency
- **How an LED works (4–5 marks):** "A heavily doped, **direct-bandgap** compound junction (GaAsP, GaN, AlGaInP). Under forward bias electrons are injected into the p side and holes into the n side; when an electron recombines with a hole across the gap it releases energy as a **photon** rather than heat, since the transition needs no phonon in a direct-gap material. The emitted wavelength follows λ = hc/E_G, so the bandgap fixes the **colour** — larger E_G → shorter wavelength (GaN ≈ 3.4 eV → blue; GaP ≈ 2.26 eV → green/yellow; GaAsP ≈ 1.9 eV → red). LEDs need a series current-limiting resistor and typically drop 1.7–3.4 V."
- **Zener regulation:** see §4.12(iii).
- **Clamper (4 marks, P3 4a i):** "A capacitor in series with the input and a diode across the output. The capacitor charges through the diode on the first appropriate half-cycle and then holds that charge (R_LC ≫ T), so it acts as a DC battery in series with the source. The result is that the whole waveform is **shifted vertically** so that one of its peaks is 'clamped' at ≈ 0 V (or at −V_ref/+V_ref if a bias battery is added) — the shape and peak-to-peak value are unchanged."
- **Diode applications to list (4 marks):** rectification (power supplies), signal detection/demodulation of AM, voltage regulation and reference (Zener), clipping/clamping and waveform shaping, voltage multiplication, freewheel/flyback protection across relays and motors, logic gates (diode AND/OR), light emission and detection (LED, photodiode, solar cell), varactor tuning.
- **Diode in signal detection (3 marks, P13 1c-I):** a series diode plus RC low-pass across the load rectifies the AM carrier and the capacitor follows the modulation envelope while smoothing the carrier — i.e. an envelope detector recovering the audio.
- **Diode logic gates (3 marks, P13 1c-II):** OR gate = two diodes with anodes at the two inputs and cathodes tied to the output with a pull-down resistor (output high if any input is high); AND gate = two diodes with cathodes at the inputs, anodes tied to the output with a pull-up resistor to V_CC (output high only if both inputs are high). Note the ≈ 0.7 V level offset per stage, which is why diode logic does not cascade.

### 5.13 Dark-activated relay (P3 1f, P10 1g, P13 4e — 3–4 marks)
"The phototransistor and the 100 kΩ potentiometer form a light-sensitive voltage divider driving the base of the switching transistor. **In light**, the phototransistor's illuminated base–collector junction generates carriers, so it conducts strongly and pulls the driver transistor's base voltage down (shunting the base current away) — the driver stays cut off and the relay is de-energised. **In darkness**, the phototransistor's current collapses to near zero, so base current now flows through the pot into the driver transistor, which saturates; its collector current energises the **relay coil**, whose contacts switch the external load (e.g. a lamp) on. The 100 kΩ pot sets how much of the divider voltage reaches the base and hence the light level at which switching occurs — i.e. the **sensitivity/threshold**. A diode is normally connected across the coil to absorb the inductive back-e.m.f. when the transistor turns off, protecting it."

### 5.14 Advantages of semiconductor devices over vacuum tubes (4 marks; 5/15)
Any four of: much smaller and lighter; no filament/heater so far lower power consumption and no warm-up time; low operating voltages; longer life and much higher mechanical ruggedness (no glass envelope or vacuum to lose); far cheaper in mass production; can be integrated by the million onto one chip (ICs); less heat generated, so simpler cooling; instantaneous operation and lower noise in small-signal use.

### 5.15 Miscellaneous recurring one-liners
- **"Why are metals better conductors than semiconductors?" (2 marks):** metals have overlapping/partly filled bands, so an enormous density of free electrons (~10²⁸ m⁻³) exists at all temperatures with no gap to cross; semiconductors have a forbidden gap and only ~10¹⁶ m⁻³ thermally generated carriers at 300 K.
- **"Silicon converts sunlight to electricity but wood cannot" (1–2 marks):** silicon's band gap (1.12 eV) is smaller than the energy of visible photons (≈1.8–3.1 eV), so sunlight can excite valence electrons across it, and the built-in field of a pn junction separates the resulting electron–hole pairs into a current. Wood is an insulating organic material with a very large gap and no crystalline pn junction, so visible photons cannot generate free carriers and any excited charge cannot be collected.
- **"Why is the collector made larger than the base and emitter?" (1–2 marks):** the collector dissipates the most power (it carries nearly the full collector current across the largest voltage, V_CB), so its larger volume and surface area act as a heat sink; the larger junction area also improves collection efficiency of carriers arriving from the wide-area base region.
- **"Difference between a PNP and an NPN transistor" (1–4 marks):** in an NPN, a thin p-type base is sandwiched between n-type emitter and collector, conduction is mainly by **electrons**, the collector and base are biased **positive** with respect to the emitter, and conventional current flows *into* the base and collector and out of the emitter; in a PNP everything is reversed (n-type base between p-type emitter and collector, conduction mainly by **holes**, collector and base **negative** with respect to emitter, current flows out of the base and collector). The symbol's emitter arrow points *out* for NPN and *in* for PNP. NPNs are usually preferred because electron mobility exceeds hole mobility, giving faster, higher-current devices.
- **"Diode vs transistor" (2 marks):** a diode is a single pn junction, two terminals, unidirectional conduction — no amplification; a transistor has two interacting junctions and three terminals, and the current in one junction controls the current in the other, giving amplification and switching.
- **"Origin of the barrier potential"** — see §5.1.
- **"Define biasing" (1 mark, P18 5c):** applying fixed DC voltages/currents to a device's terminals to establish a desired quiescent operating point so that the signal is processed in the intended region (e.g. active region for linear amplification).
- **"Name two transistor biasing methods" (2 marks):** fixed/base-resistor bias, emitter bias, collector-feedback bias, voltage-divider bias.
- **"Four methods of fabricating a pn junction" (4 marks):** **grown junction** (dopant type is changed in the melt while the crystal is being pulled, so the junction grows in place); **alloyed/fused junction** (a pellet of trivalent metal, e.g. indium, is melted onto an n-type wafer and on recrystallising forms the p region); **diffused junction** (the wafer is heated in a dopant-rich gas so dopant diffuses in through an oxide mask — the planar process); **epitaxial growth** (a doped single-crystal layer is deposited on the substrate from the vapour phase); **ion implantation** (dopant ions are accelerated into the surface, then annealed). Grown-junction and alloying carry 3 marks each in P1/P4 — give the process, one advantage (grown: very clean, uniform; alloyed: simple, cheap, low-cost power diodes) and one limitation (grown: expensive, poor control of junction area; alloyed: irregular junction geometry, poor high-frequency performance).
- **"Three factors that β_DC depends on" (3 marks, P2):** the base width and doping ratio (emitter doping ≫ base doping and a thin base ⇒ high β), the operating collector current level, and temperature (β rises with T); also collector-emitter voltage and unit-to-unit process spread.
- **"Two golden rules of the ideal op-amp" (2 marks, P2):** (i) infinite open-loop gain and input impedance ⇒ **no current flows into either input**; (ii) with negative feedback the output adjusts so that the two inputs are at the **same potential** (virtual short / zero differential input).
- **Inverting amplifier gain (4 marks):** the inverting input is a virtual earth, so I_in = V_in/R1 flows entirely through the feedback resistor: V_out = −I_in R2 = −V_in R2/R1 ⇒ **Gain = −R2/R1**.
- **Op-amp integrator (6 marks):** replace R2 by C. Virtual earth ⇒ V_in/R = −C dV_out/dt ⇒ **V_out = −(1/RC)∫V_in dt**.
- **"Four advantages of negative feedback" (4 marks, P2):** gain becomes stable and independent of device parameters/temperature; bandwidth increases; distortion and noise generated inside the loop are reduced; input and output impedances can be set as desired (raised or lowered by the loop gain).
- **20-mark essay (P9/P12) — "ten applications/importance of semiconductors in daily life":** write **ten separately numbered points, each with a device + its role**: (1) diodes for rectification in every mains power supply/charger; (2) transistors as switches and amplifiers in radio, TV and audio; (3) ICs/microprocessors as the CPU of computers and phones; (4) memory chips (RAM/flash) for data storage; (5) LEDs for lighting, displays and indicators; (6) photodiodes/solar cells for solar power and light sensing; (7) thermistors and semiconductor sensors in thermometers, engine management and medical instruments; (8) laser diodes in optical fibre communication, DVD drives and barcode scanners; (9) power semiconductors (thyristors, IGBTs, MOSFETs) in motor drives, inverters and welding sets; (10) semiconductor detectors and image sensors (CCD/CMOS) in cameras, X-ray and security equipment. Add a short closing paragraph on size/cost/reliability/energy-efficiency benefits.
- **P1/P4's 12-mark "SIX functions or parts of the computer which require electronic parts":** CPU (integrated transistor logic performing arithmetic and control), RAM (semiconductor memory cells storing running data), power supply unit (rectifier diodes + regulators converting mains AC to stable DC rails), motherboard bus/chipset (transistor-based drivers routing signals between subsystems), storage (SSD flash transistors / hard-disk read amplifier), display and GPU (LED/LCD driver electronics), input–output interfaces (USB transceivers, ADC/DAC for audio), and the clock/oscillator circuit that times every operation. **State the role of each** — the paper explicitly demands it, and half the marks are there.

---

## 6. Figure-dependent questions — you MUST open the original files

The extraction captured question wording and any numbers typed as text, but **every circuit diagram, waveform, characteristic curve and band diagram was lost** (they appear as blanks or `[pic]`). The following recurring questions cannot be fully rehearsed from the text alone — go to the original PDFs/DOCs and copy the component values and waveform shapes onto one reference sheet.

| Question | Where | What is missing |
|---|---|---|
| β = 100/150, V_BE = 0.5 V, V_CC = 15 V → I_B, I_C, I_E, V_CE, V_CB, load line | P7 1j, P8 1j, P10 3d, P13 3d, P14 1j, P15 3d, P16 Q3d, P18 1k & 3e | R_B, R_C and the base supply. My §4.4 uses **200 kΩ / 2 V / 6 kΩ inferred from stray text-box labels** — confirm |
| "β_DC of the transistor in Figure 2?" (3 marks) | P1/P4 1f, P7 3e, P8 3e, P14 3e, P18 1g | The whole circuit: which currents/voltages are printed on it |
| Radio amplifier stage (β = 85 or 90), current through R2/R4, V_CE, load line, TR2/TR3 bias method | P1/P4 1c, P11 2c, P13 5c, P15 5b, P16 Q4d | R1–R5, V_CC, coupling arrangement |
| Voltage-divider bias: equivalent circuit, V_B(eq), R_B(eq), I_C, V_CE | P3 5b, P11 2b, P13 5b, P15 5a, P18 5e | R1, R2, R_C, R_E, V_CC |
| Fixed-bias load line and Q-point | P5/P6 3c, P7 3c, P10 5d, P17 Q3c | R_B, R_C, V_CC |
| Voltage multiplier: name it, capacitor voltages, V_AB | P1/P4 2c, P5/P6 1g, P10 1f, P11 3c, P16 1g, P17 1j | Number of stages and diode/capacitor orientation (doubler vs tripler vs quadrupler) — this decides the multiplication factor |
| Zener regulator, "input 30 V, estimate output" | P5/P6 1e, P7 1e, P10 4f, P11 5a | **V_Z** and R_S values; series vs shunt topology |
| Zener limiting circuits — "determine the output voltage for each" | P13 1a | Two circuits' Zener values and orientations |
| Clipper/clamper/square-wave/R_L waveform outputs | P3 4a, P7 Q5c, P8 Q5c, P13 2d, P14 4d & Q5c, P15 1b, P16 1f, P17 Q3a | Input waveform amplitude and the diode/bias arrangement |
| "Average DC current through R_L" | P13 1f, P15 1i | Whether half- or full-wave, V_p, R_L |
| Base current 50 µA + 5 V across R_C → β | P13 1g, P15 1j, P16 1i | **R_C** (§4.9 assumed 1 kΩ purely as an illustration) |
| LED lighting circuit — max LED current (V_BE = 0.6 V, gain 90) | P5/P6 Q4a, P17 Q4d | R_B, R_C, V_CC, LED forward drop |
| I_C(sat), I_B for saturation, minimum V_IN | P8 Q5d, P14 Q5d, P11 1h | V_CC, R_C, R_B |
| Collector characteristic curves + DC load line → I_C(sat), V_CE(cutoff), Q-point I_B/I_C/V_CE | P3 1h, P7 Q5b | The curve family and load-line intercepts — pure graph reading |
| Op-amp: I_in, I_f, V_out, closed-loop gain | P1/P4 Q4 | R1, R2, V_in |
| Band-gap diagram categories (Figure 1) | P5/P6 1b, P7 1b, P17 1g | The three diagrams — though the answer is always conductor/semiconductor/insulator by gap width |
| Half-wave average value "in Figure 1" | P9/P12 1b | V_p of the plotted waveform |
| R_B and R_L design (I_C = 10 mA, V_CE = 5 V) | P9/P12 1d | **V_CC** |
| Figure 4 "output current" / "explain circuit operation" | P3 1g, P10 1h | Entire circuit unidentified |
| I_B…V_CB with β = 150 "Figure 4–9" | P9/P12 Q3a | All resistors and supplies |
| 7-segment LED display of "7"/"3"/"6"/"2" | P13 1b, P15 1e | The A–G segment lettering map (answer depends on which segment is which — but standard mapping: 7 = A,B,C; 3 = A,B,C,D,G; 6 = A,C,D,E,F,G; 2 = A,B,D,E,G) |
| Gate-biased JFET Fig 3 | P8 Q4d | Values *were* printed in text — §4.18(b) is complete |

**Action item for Week 8:** open all 18 files, photograph/transcribe every figure into a single "figure value sheet", then redo §4.4, §4.6, §4.7, §4.9, §4.11, §4.13 and §4.17 with the real numbers.

---

## 7. Week-by-week study plan
*(Today: 04 August 2026 → retake mid-October 2026 ≈ 10 weeks. Sequenced so that each week depends only on earlier weeks. Weighted toward Band 1/Band 2 archetypes.)*

**Week 1 (4–9 Aug) — Semiconductor foundations.** Band theory and band-gap classification (§5.3), intrinsic vs extrinsic, holes, negative temperature coefficient (§5.4), doping and p-type formation including the 2-D crystal drawing (§5.2), donor/acceptor examples and semiconductor classes (§5.11), excitation mechanisms (§5.10), silicon-vs-wood, advantages over vacuum tubes (§5.14).
*Targets: archetypes 1, 8, 14, 15, 27, 28, 35, 40, 43. That is already ~12–15 marks of Section A in a typical paper.*
Drill: §4.19, §4.20, §4.21 (the three "rare but fully solvable" calculations — cheap insurance).

**Week 2 (10–16 Aug) — The pn junction.** Depletion-layer and barrier-potential formation, forward/reverse behaviour (§5.1); barrier potential vs mobility; fabrication methods (§5.15). Then hammer **V_bi (§4.2)** — all three variants, including writing out the n_i = 10²⁰ cm⁻³ error line from memory, plus the P5/P6 Boltzmann typo.
*Targets: archetypes 3, 6, 29, 46 — the single most reliable calculation in the unit after β.*

**Week 3 (17–23 Aug) — Diodes: theory + Shockley.** I/V characteristics of Si vs Ge, threshold and breakdown voltage (§5.8), the full **lab experiment description** (this alone is worth 6–9 marks in eight papers), Zener characteristics and regulation (§4.12, §5.8).
Drill: **§4.3 Shockley** in all four printed forms — 300 K, 400 K, I_S = 10 nA (with the flag), and the P3 reverse-bias/I_S = 0.1 A version.
*Targets: archetypes 4, 12, 22, 23, 31, 33.*

**Week 4 (24–30 Aug) — Diode circuits & rectifiers.** Half-wave and bridge/centre-tapped operation, waveforms, ripple, filter capacitor, bridge advantages (§5.9). Then all of **§4.10 (a)–(g)** numerically, including the under-specified P2 bridge question and the garbled P18 input — practise *writing the flag sentence* as part of the answer. Add voltage multipliers (§4.11), LED theory and 7-segment (§5.12), clipper/clamper theory, diode applications list (§5.12).
*Targets: archetypes 17, 18, 19, 20, 32, 36, 16(theory half).*

**Week 5 (31 Aug – 6 Sep) — BJT fundamentals.** Structure and symbols, PNP vs NPN (§5.15), I_E = I_B + I_C, α/β relationships. Drill **§4.1 (β = 139)** and **§4.5 (α)** until they take 30 seconds. Operating regions + bias conditions table and the CE characteristic sketch (§5.5); CB/CE bias circuit sketches; "collector made larger / slower than FET"; BJT as a switch.
*Targets: archetypes 5, 10, 13, 24, 34, 37, 41, 48.*

**Week 6 (7–13 Sep) — BJT biasing and load lines I.** Fixed/base bias: derive I_C = β(V_CC − V_BE)/R_B and the **instability proof (§4.6)** in full, including the V_BE = 7 V typo handling. Full solve of **§4.4** (β = 100 and β = 150 versions) plus load-line construction and Q-point plotting. Saturation design (§4.23), P11's "show the graph's I_C(sat) and V_CE(cutoff)" (§4.17).
*Targets: archetypes 11, 30, 34, plus every load-line sub-question in the papers.*

**Week 7 (14–20 Sep) — BJT biasing and load lines II.** Voltage-divider bias: Thévenin equivalent, V_B(eq), R_B(eq), I_C, V_CE, and *why* it is stable (§4.13). Work the fully-numeric P2 template (§4.13 lower half) twice from a blank page. Then the multistage **radio amplifier method (§4.7)** and the βDC-from-Figure-2 routine (§4.8).
*Targets: archetypes 21, 25, 26.*

**Week 8 (21–27 Sep) — FETs + the figure sweep.** JFET structure, gate control, drain characteristics and all four labelled regions, transfer curve, unipolarity; depletion vs enhancement MOSFET; FET-vs-BJT list (§5.6, §5.7). Drill **§4.18 (a)(b)(c)**.
**Second half of the week: execute the §6 figure sweep.** Open all 18 originals, transcribe every component value and waveform into one sheet, and redo §4.4/4.6/4.7/4.9/4.11/4.13/4.17 with the real numbers.
*Targets: archetypes 2, 7, 42, 44, and closing the whole figure gap.*

**Week 9 (28 Sep – 4 Oct) — Loose ends + timed paper 1.** Mop up the Occasional/Rare band: dark-activated relay (§5.13), op-amp block (§4.22, §5.15), the 20-mark applications essay and the six-computer-parts answer (§5.15), transistor-characteristics experiment, half- vs full-wave comparison essay.
Then sit **P18 (14/04/2026)** — the most recent paper — under strict 2-hour, closed-book conditions. Mark against §4 and §5. Log every archetype you lost marks on.

**Week 10 (5–11 Oct) — Timed paper 2 + targeted repair.** Sit **P16 (30/07/2025)** or **P17 (03/12/2025)** under exam conditions (choose the one closer in style to your stream; if you are on the part-time/B.Ed paper, sit **P12** instead and add **P9**). Spend the remaining days *only* on the archetypes you dropped marks on in Weeks 9–10. Do not re-read material you already answer cleanly.

**Exam week (mid-Oct) — final 48 hours.** One pass over: §4.1 (β = 139), §4.2 (V_bi + the n_i flag line), §4.3 (5.8 mA / 10 fA), §4.4 (I_B = 7.5 µA → I_C = 0.75 mA → V_CE = 10.5 V), §5.1 (depletion layer), §5.2 (p-type), §5.5 (regions table), §5.6 (FET vs BJT), §5.9 (rectifier formula table), plus the symbol set (Zener, rectifier diode, LED, NPN, PNP, N-channel JFET). Those nine items alone have covered well over half of Section A in every paper in this set.