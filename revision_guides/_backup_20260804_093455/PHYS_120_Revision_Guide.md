# PHYS 120 — Basic Electronics — Exam-Focused Retake Revision Guide
Kabarak University · Y1S1/Y1S2 (BSc Comp. Sci., Telecoms, BEd Science, BSc General) · Compiled from 18 supplied past papers (16 distinct) · Retake sitting: mid-October 2026 · Today: 04 Aug 2026

---

## 0. Papers used (source list)

| # | Book ID | Sitting / date as printed | Release label given | Notes |
|---|---|---|---|---|
| **P1** | 501 | 2nd Sem 2020/2021, Y1S1 (no date/time printed) | April/May 2021 | **Exact duplicate of P4** — counted once |
| **P2** | 3053 | 2008/2009, Y1S2, Friday 27/03/2009, 9–11 a.m. | April 2009 | Legacy paper; only paper with op-amp/feedback content and a full constants sheet |
| **P3** | 5256 | 2nd Sem 2020/2021, Y1/S2 Regular, 18/08/2021, 9–11 a.m. | August 2021 | |
| **P4** | 5547 | 2nd Sem 2020/2021, Y1S1 | April 2021 | **Exact duplicate of P1** — not counted separately |
| **P5** | 7295 | 1st Sem 2022, Y1S1/Y1S2, 13/04/2022, 11:30–1:30 | April 2022 | **Exact duplicate of P6** — counted once |
| **P6** | 7403 | 1st Sem 2022, 13/04/2022, 11:30–1:30 | April 2022 | **Duplicate of P5** — not counted separately |
| **P7** | 8441 | 1st Sem 2023, Y1S2, 14/04/2023, 11:30–1:30 | April 2023 | Text OCR'd from `.doc`: `[pic]` placeholders, `(` substituted for β/α/Ω/µ. Question numbering is internally broken (two "Q3"s, a "Q5" labelled "4.") |
| **P8** | 9131 | 2nd Sem 2023, Y1S2, 15/08/2023, 11:30–1:30 | August 2023 | Same OCR artifacts; **near-identical to P14** (Q1, Q3, Q5 identical; Q2 & Q4 differ) |
| **P9** | 9437 | 2nd Sem 2022, Y1/S2 Part-Time (BEd), 26/07/2022, 2–4 p.m. | August 2022 | **Near-identical to P12** (same six Section-A items, same Q2–Q5); part-time BEd stream — a distinctly different question bank |
| **P10** | 10618 | 3rd Sem 2023, Y1/S2 Regular, 05/12/2023, 11:30–1:30 | Dec 2023 | Section-B question numbers partly missing in extraction |
| **P11** | 12149 | 1st Sem 2024, Y1S2 Regular, 11/04/2024, 9–11 a.m. | April 2024 | |
| **P12** | 12627 | 1st Sem 2024, Y1/S2 Part-Time (BEd), 11/04/2024, 9–11 a.m. | April 2024 | **Near-duplicate of P9** (marks differ slightly) |
| **P13** | 13792 | 2nd Sem 2024, Y1S2 Regular, 26/08/2024, 9–11 a.m. | August 2024 | |
| **P14** | 14687 | 3rd Sem 2024, Y1S2, 02/12/2024, 9–11 a.m. | Dec 2024 | **Near-duplicate of P8** |
| **P15** | 16286 | 1st Sem 2025, Y1S1/Y1S2, 25/03/2025, 11:30–1:30 | April 2025 | Contains an internal repeat ("silicon vs wood" asked twice in Section A) |
| **P16** | 17325 | 2nd Sem 2025, Y1S1/Y1S2, 30/07/2025, 2–4 p.m. | September 2025 | Asks the built-in-potential calculation **twice** (1j and Q5d) |
| **P17** | 18340 | 3rd Sem 2025, Y1S1/Y1S2 Regular, 03/12/2025, 9–11 a.m. | March 2026 | Table 1 (bandgaps) survived extraction; all figures lost |
| **P18** | 19351 | 1st Sem 2026, Y1S2, 14/04/2026, 2–4 p.m. | June 2026 | **Most recent paper — highest predictive weight.** OCR artifacts as P7/P8 |

**Working set for frequency analysis: 16 distinct papers** = P1(=P4), P2, P3, P5(=P6), P7, P8, P9, P10, P11, P12, P13, P14, P15, P16, P17, P18.

**Extraction quality warning:** *every* circuit diagram, waveform, load-line graph and characteristic-curve figure in *every* paper was lost (`[pic]`, "Figure N" with nothing after it). Component values printed inside figures are therefore unavailable — see §6. In P7/P8/P14/P18 the Greek letters and Ω/µ symbols were mangled by OCR (`(DC` = β<sub>DC</sub>, `10((` = 10 Ω, `20 (` = 20 Ω, `50 μA` survived). Stray figure text-box labels **"200 kΩ / 2 V / 6 kΩ / Vcc"** appear at the very end of P7, P8, P14 and P18 — these are almost certainly the labels of the recurring "βDC of the transistor in Figure 2" circuit (see §4.5).

---

## 1. Exam structure (as actually observed)

- **Time: 2 hours** in every paper that prints a time (9:00–11:00, 11:30–1:30, or 2:00–4:00 depending on sitting — check your own timetable).
- **Total: 70 marks.** Section A = 30, Section B = 2 × 20 = 40.
- **Section A — Question 1, COMPULSORY, 30 marks.** Broken into 8–13 lettered sub-parts worth 1–6 marks each. Always a mix of: circuit symbols (1 mark each), one-line definitions, one or two short numericals (β, built-in potential, rectifier average value), and one figure-based item.
- **Section B — 40 marks, "ANSWER ANY TWO", each question 20 marks.**
  - **2009 (P2):** only three optional questions (Q2–Q4) → choose 2 of 3.
  - **2021 onward (all other papers):** four optional questions (Q2–Q5) → choose 2 of 4. More room to dodge a weak topic.
- **Section labelling** appears from P3 (Aug 2021) onward ("SECTION A: (COMPULSORY) … SECTION B … ANSWER ANY TWO"). P1/P4 and P2 use the older wording "Answer Question 1 and any other two" — same structure.
- **Constants sheet is inconsistent — do not rely on it:**
  - P2: e = −1.6×10⁻¹⁹ C, π = 3.14, k = 1.38×10⁻²³ J/K, η(Ge) = 1, 1 eV = 1.6×10⁻¹⁹ J
  - P3: q = 1.602×10⁻¹⁹ C only
  - P5/P6: q = 1.6×10⁻¹⁹ C and **"k_B = 1.38×10⁻³⁸ J/K" (⚠ typo, see §4.2)**
  - P10, P13: q and k both given correctly
  - P15, P16, P17: k_B, q, **and "Room Temperature = 300 K"**
  - P1, P7, P8, P9, P11, P12, P14, P18: **no constants printed at all** → **memorise k = 1.38×10⁻²³ J/K, q = 1.6×10⁻¹⁹ C, and V_T = kT/q ≈ 0.0259 V at 300 K.**
- **Two question banks are in circulation.** The Regular-stream bank (P1, P3, P5, P7, P8, P10, P11, P13–P18) is the dominant one. The **Part-Time BEd bank (P9, P12)** is a different, much shorter, more descriptive paper (half-wave rectifier, LED, RB/RL design, "ten applications of semiconductors", "describe an experiment for transistor characteristics"). If you are re-sitting on the Regular stream, weight P18 → P17 → P16 → P15 → P13 most heavily; but skim P9/P12 anyway, since their items (LED operation, p-type 2-D crystal sketch, transistor-as-switch) recur in the Regular bank too.

**Practical implication:** Section A is compulsory and made of ~10 cheap recurring items — it is your densest mark source and is *highly* predictable (§2). In Section B you need only 2 of 4, but prepare **at least 3** of the big recurring blocks (diode/rectifier block, BJT bias/load-line block, semiconductor-physics/doping block) so two are always answerable.

---

## 2. Topic frequency analysis (16 distinct papers)

Paraphrases and near-verbatim repeats are counted as one archetype. **★** = repeated with *identical numbers*.

| # | Archetype | Papers | Freq | Band |
|---|---|---|---|---|
| A1 | **"Describe how a pure semiconductor is doped to achieve p-type" / "structure of semiconductors and how converted to P-type" / "2-D crystal illustration of p-type" / "resulting material when doped with acceptors"** | P2,P3,P5,P7,P9,P10,P11,P12,P13,P15,P16,P17,P18 | **13/16** | **Guaranteed** |
| A2 | **BJT operating regions (cutoff / saturation / active-linear / breakdown) — mark on I/V curves + state biasing conditions** | P1,P3,P5,P7,P9,P10,P11,P12,P13,P15,P16,P17 | **12/16** | **Guaranteed** |
| A3 | **FET vs BJT — comparisons / advantages of FETs / disadvantages of BJTs / MOSFET vs BJT** | P1,P2,P5,P7,P8,P10,P11,P14,P16,P17,P18 | **11/16** | **Guaranteed** |
| A4 | **Built-in potential barrier V_bi of a pn junction (3 numeric variants — 2 of them contain an impossible n_i, §4.2)** | P1,P5,P7,P10,P11,P13,P14,P15,P16(×2),P17 | **10/16** | **Guaranteed** |
| A5 | **Formation of the depletion layer / barrier potential in a pn junction** | P1,P5,P7,P8,P10,P13,P14,P15,P17,P18 | **10/16** | **Guaranteed** |
| A6 | **Bandgap / energy gap: define + use it to classify conductor / semiconductor / insulator (often "label Figure 1 categories")** | P1,P2,P5,P7,P8,P11,P14,P16,P17,P18 | **10/16** | **Guaranteed** |
| A7 | **Describe an experiment / draw the lab circuit for determining diode I-V characteristics** | P5,P7,P8,P10,P11,P14,P15,P16,P17,P18 | **10/16** | **Guaranteed** |
| A8 | **Draw circuit symbols (PNP, NPN, N-channel JFET, Zener, rectifier diode, LED)** | P1,P3,P7,P10,P11,P13,P15,P16,P17,P18 | **10/16** | **Guaranteed** |
| A9 | **Rectifier numerical (V_dc, I_dc, average value, ac power, rms of secondary) — any variant** | P2,P5,P7,P8,P13,P14,P15,P17,P18 | **9/16** | **Guaranteed** |
| A10 | **JFET: gate voltage controls current / n-channel operation with diagram / output characteristics & regions / "why unipolar"** | P5,P7,P8,P10,P13,P14,P16,P17,P18 | **9/16** | **Guaranteed** |
| A11 | **β from I_E = 2.8 mA, I_B = 20 µA ★ (identical numbers every time)** | P3,P5,P7,P10,P13,P15,P16,P17 | **8/16** | **Guaranteed** |
| A12 | **Transistor currents/V_CE/V_CB + load line for "β = 100 (or 150), V_BE = 0.5 V, V_CC = 15 V" ★** | P7,P8,P10,P13,P14,P15,P16,P18 | **8/16** | **Guaranteed** |
| A13 | **Draw npn BJT circuits with correct biasing: (i) common base (ii) common emitter** | P7,P8,P10,P13,P14,P15,P16,P17 | **8/16** | **Guaranteed** |
| A14 | **Donor / acceptor impurity — "give two examples of each" / "name two acceptor atoms and say why 'acceptors'"** | P1,P5,P7,P11,P13,P15,P17,P18 | **8/16** | **Guaranteed** |
| A15 | **Temperature effect: why conductivity ↑ in semiconductors but ↓ in metals / negative temperature coefficient of resistance** | P2,P3,P8,P10,P13,P14,P15,P18 | **8/16** | **Guaranteed** |
| A16 | **Load-line drawing + Q-point marking (any circuit)** | P1,P3,P5,P7,P8,P10,P11,P13,P14,P15,P16,P17,P18 | **13/16** | **Guaranteed** |
| B1 | **Excitation mechanisms in semiconductors (name/explain THREE) / "three ways of increasing current flow"** | P7,P9,P10,P12,P13,P15,P17 | 7/16 | High-frequency |
| B2 | **Voltage multiplier (doubler/tripler/quadrupler): "V_in = 10 V (P10: 12 V) — name the circuit, explain operation, find voltage across capacitors / across AB"** | P1,P5,P7,P10,P11,P16,P17 | 7/16 | High-frequency |
| B3 | **PNP vs NPN: state the difference / draw pnp and show its potentials** | P8,P9,P12,P13,P14,P15,P16 | 7/16 | High-frequency |
| B4 | **Shockley diode current: I_S = 10⁻¹⁴ A, v_F = +0.70 V, v_R = −0.70 V ★ (P17 changes T to 400 K)** | P5,P7,P13,P15,P17,P18 | 6/16 | High-frequency |
| B5 | **Voltage-divider bias: draw equivalent circuit, find V_TH & R_TH, estimate I_C and V_CE** | P2,P3,P11,P13,P15,P18 | 6/16 | High-frequency |
| B6 | **Full-wave / bridge rectifier: draw circuit, explain operation, input & output waveforms, advantages of bridge** | P2,P5,P7,P8,P14,P18 | 6/16 | High-frequency |
| B7 | **Threshold voltage & breakdown voltage explained from the Si I/V characteristic** | P7,P8,P10,P14,P16,P18 | 6/16 | High-frequency |
| B8 | **Zener diode: V-I characteristic, how it regulates, reverse-bias plot / determining V_Z / limiting circuits** | P3,P7,P8,P13,P14,P16 | 6/16 | High-frequency |
| B9 | **"Why is the collector made larger?" + "Why is a BJT slower in switching than a FET?"** | P1,P7,P8,P11,P14,P18 | 6/16 | High-frequency |
| B10 | **Clipper / clamper / limiter / diode-network output-waveform sketching** | P3,P8,P10,P13,P14,P15 | 6/16 | High-frequency |
| B11 | **Radio multistage amplifier: β_DC = 85 (P1) or 90 (rest); find current through R2/R4, V_CE of TR2, load line** | P1,P11,P13,P15,P16 | 5/16 | High-frequency |
| B12 | **β_DC of the transistor in "Figure 2" (200 kΩ / 2 V / 6 kΩ / Vcc circuit) ★** | P1,P7,P8,P14,P18 | 5/16 | High-frequency |
| B13 | **Four advantages of semiconductor devices over vacuum tubes** | P2,P8,P14,P15,P18 | 5/16 | High-frequency |
| B14 | **Methods of fabricating pn junctions (grown junction, alloying, diffusion, epitaxial, ion implantation)** | P1,P3,P14,P17,P18 | 5/16 | High-frequency |
| B15 | **Origin of minority charge carriers / name charge carriers in semiconductors** | P7,P8,P10,P14,P17 | 5/16 | High-frequency |
| B16 | **BJT as a switch: conditions / I_C(sat), I_B for saturation, minimum V_IN / show saturation & cutoff on graph** | P8,P9,P11,P12,P14 | 5/16 | High-frequency |
| B17 | **Applications of semiconductors / diodes ("ten applications", "four diode applications", "six computer functions", signal detection & logic gates)** | P1,P9,P12,P13,P16,P18 | 6/16 | High-frequency |
| C1 | **Fixed-bias circuit: "show the bias method is unstable" + load line (V_BE printed as 7 V in P5/P6 — typo, §4.11)** | P5,P7,P10,P17 | 4/16 | Occasional |
| C2 | **Voltage regulator: "which element dictates the maximum source voltage? input = 30 V DC, estimate the output, explain operation" ★** | P5,P7,P10,P11 | 4/16 | Occasional |
| C3 | **Half-wave rectifier: draw + explain / average value of the rectified voltage / sketch waveforms** | P9,P12,P17,P18 | 4/16 | Occasional |
| C4 | **Semiconductor classes with two examples each (oxide, ternary, binary, elemental)** | P13,P14,P15,P18 | 4/16 | Occasional |
| C5 | **How an LED works** | P3,P9,P12,P16 | 4/16 | Occasional |
| C6 | **"Silicon converts sunlight to electricity but wood cannot — explain why" ★** | P10,P13,P15(×2) | 3/16 | Occasional |
| C7 | **Dark-activated relay with 100 K pot + phototransistor — explain operation ★** | P3,P10,P13 | 3/16 | Occasional |
| C8 | **Base current 50 µA, 5 V dropped across R_C → find β_DC ★** | P13,P15,P16 | 3/16 | Occasional |
| C9 | **α_DC calculation (P8/P14: I_C=8.23 mA, I_E=8.69 mA ★; P18: I_C=10.5 mA, I_B=100 µA)** | P8,P14,P18 | 3/16 | Occasional |
| C10 | **JFET transfer curve from I_DSS = 12 mA, V_P = 6 V ★ (+ well-biased n-channel circuit)** | P1,P5,P17 | 3/16 | Occasional |
| C11 | **Depletion-mode vs enhancement-mode MOSFET / E-MOSFET drain curves** | P2,P8,P10 | 3/16 | Occasional |
| C12 | **Collector-characteristic read-off: I_C(sat), V_CE at cutoff, approximate Q-point (I_B, I_C, V_CE) from a printed graph** | P3,P7 | 2/16 | Occasional |
| D1 | RB & RL design for I_C = 10 mA, V_CE = 5 V, β = 90, V_BE = 0.6 V ★ | P9,P12 | 2/16 | Rare |
| D2 | β_DC and I_E from I_B = 50 mA(!), I_C = 3.65 mA ★ (unit typo, §4.17) | P9,P12 | 2/16 | Rare |
| D3 | I_B, I_C, I_E, V_BE, V_CE, V_CB with β_DC = 150 ("Figure 4–9") | P9,P12 | 2/16 | Rare |
| D4 | Describe an experiment for determining **transistor** characteristics | P9,P12 | 2/16 | Rare |
| D5 | LED-driver transistor circuit: max LED current, V_BE = 0.6 V, gain 90 ★ | P5,P17 | 2/16 | Rare |
| D6 | 7-segment LED display: how to display "7"/"3" (P13) or "6"/"2" (P15) | P13,P15 | 2/16 | Rare |
| D7 | Effect of barrier potential on charge mobility and how to overcome it | P13,P15 | 2/16 | Rare |
| D8 | Op-amp: golden rules, inverting-gain derivation, integrator, I_in/I_f/V_out, closed-loop gain | P1,P2 | 2/16 | Rare (last seen 2021) |
| D9 | Conductivity derivation + numeric σ/ρ + resistance of a doped Si bar | P3 | 1/16 | Rare |
| D10 | Photon-excitation table (400 nm vs Si/GaP/GaN bandgaps) | P17 | 1/16 | Rare |
| D11 | Two reverse-breakdown mechanisms (Zener vs avalanche) | P3 | 1/16 | Rare |
| D12 | Negative-feedback advantages + closed-loop gain (A = 100, β = 0.1) | P2 | 1/16 | Rare |
| D13 | Classify transistors using a family tree | P18 | 1/16 | Rare |
| D14 | Oscilloscope-output fault diagnosis on "Figure 1/4" circuit | P16,P17 | 2/16 | Rare |
| D15 | Define biasing + name two biasing methods | P18 | 1/16 | Rare |

---

## 3. Ranked archetypes (study priority order)

### TIER 1 — GUARANTEED (8–13 of 16 papers). Do these until reflex; they alone cover most of Section A and one full Section-B question.
1. **p-type doping / structure of semiconductors** (A1, 13/16) — §5.1
2. **Load line + Q-point drawing** (A16, 13/16) — §4.4, §4.11–4.13
3. **BJT operating regions + biasing conditions** (A2, 12/16) — §5.3
4. **FET vs BJT comparisons** (A3, 11/16) — §5.4
5. **Built-in potential V_bi (3 variants, 2 with a bad n_i)** (A4, 10/16) — §4.2
6. **Depletion layer / barrier potential formation** (A5, 10/16) — §5.2
7. **Bandgap classification of materials** (A6, 10/16) — §5.5
8. **Diode I-V experiment description / lab circuit** (A7, 10/16) — §5.7
9. **Circuit symbols** (A8, 10/16) — free marks, §5.16
10. **Rectifier numericals** (A9, 9/16) — §4.8, §4.9
11. **JFET operation / gate control / regions / unipolar** (A10, 9/16) — §5.6
12. **β from I_E = 2.8 mA, I_B = 20 µA** (A11, 8/16) — §4.1 (literally the same numbers 8 times)
13. **β = 100/150, V_BE = 0.5 V, V_CC = 15 V current solve** (A12, 8/16) — §4.4
14. **Common-base / common-emitter bias sketches** (A13, 8/16)
15. **Donor/acceptor examples** (A14, 8/16) — §5.9
16. **Temperature coefficient of semiconductors vs metals** (A15, 8/16) — §5.8

### TIER 2 — HIGH-FREQUENCY (5–7 of 16)
17. Excitation mechanisms (B1) — §5.10
18. Voltage multiplier circuit + capacitor voltages (B2) — §4.10
19. PNP vs NPN difference / pnp