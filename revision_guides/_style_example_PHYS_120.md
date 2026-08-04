# PHYS 120 — Basic Electronics — Exam-Focused Revision Guide
Kabarak University, BSc Computer Science, Y1S2 · Compiled from 10 past papers · Finals: mid-October 2026

---

## 0. Papers used (source list)

| # | Sitting | Filename in `PHYS_120/` |
|---|---|---|
| P1 | 2020/2021 Y1S1 (undated, garbled header) | `(1).docx` and `(2).docx` — **identical duplicate**, counted once |
| P2 | 18/08/2021 — 2nd Sem 2020/2021 | base `.docx` (single space) |
| P3 | 13/04/2022 — 1st Sem 2022 | `(3).docx` and the 2-space `.docx` — **identical duplicate**, counted once |
| P4 | 05/12/2023 — 3rd Sem 2023 | the 3-space `.docx` |
| P5 | 11/04/2024 — 1st Sem 2024 | `(4).docx` |
| P6 | 26/08/2024 — 2nd Sem 2024 | `(5).docx` |
| P7 | 25/03/2025 — 1st Sem 2025 | `(6).docx` |
| P8 | 30/07/2025 — 2nd Sem 2025 | `(7).docx` |
| P9 | 03/12/2025 — 3rd Sem 2025 | `(8).docx` |
| Legacy | 27/03/2009 | `.pdf` — kept only as a structural cross-check (16-year gap; excluded from the 9-paper frequency count below) |

**9 modern papers (P1–P9)** are the working set for frequency analysis. The `.doc` binaries in the folder are old-format duplicates of the `.docx` files already listed and were not re-parsed.

---

## 1. Exam structure

Identical across all 10 papers, remarkably stable for 17 years:

- **Time:** 2 hours (start time varies: 9–11am, 11:30–1:30pm, or 2–4pm depending on sitting — check your own timetable, don't assume).
- **Total: 100 marks.**
- **Section A (compulsory):** Question 1, worth **30 marks**, broken into ~10–13 lettered sub-parts (a, b, c… or i–k), each 1–4 marks. Mixed bag: definitions, symbol-drawing, quick derivations, one or two short numericals.
- **Section B (choice):** "Answer **ANY TWO**" from the remaining questions, each worth **20 marks**. The 2009 paper only offered 3 optional questions (Q2–Q4); from 2020 onward this expanded to **4 optional questions (Q2–Q5)** — so modern papers give you more room to dodge a weak topic. Each Section B question is usually split into 2–4 sub-parts mixing one derivation/theory chunk with one calculation chunk.
- **Constants sheet** is always printed on the paper (Boltzmann's constant, elementary charge, sometimes room temperature = 300K). You do not need to memorise these, but memorise **how to use them** (see §4).

**Practical implication:** Because Section A is compulsory and stuffed with short recurring sub-questions, it is your highest-density mark source — see §3. For Section B, you only need to be fully solid on **2 of the 4** optional questions' worth of topics, but since topics rotate across the 4 slots unpredictably, prepare at least 3 of the 4 recurring "big" archetypes below to guarantee you have 2 answerable ones on the day.

---

## 2. Topic frequency analysis (9 modern papers)

Verbatim/near-verbatim repeats (same numbers, same scenario) are marked **★**.

| Archetype | Papers hit | Freq | Band |
|---|---|---|---|
| **β = IC/IB given IE=2.8 mA, IB=20 µA** ★ (exact numbers every single time) | P2,P3,P4,P5,P6,P7,P8,P9 | 8/9 | **Guaranteed** |
| **Voltage multiplier/quadrupler circuit**: "In Figure X, Vin = 10 V (or 12V) — name circuit, explain operation, find voltage across the capacitors" ★ | P1,P2,P3,P5,P7,P8,P9 | 7/9 | **Guaranteed** |
| **Built-in potential barrier Vbi of a pn junction** (3 numeric variants, see §4) | P1,P3,P4,P5,P6,P7,P8,P9 | 8/9 | **Guaranteed** |
| BJT operating regions: cutoff / saturation / active — sketch + biasing conditions | P1,P2,P6,P7,P8,P9 | 6/9 | **Guaranteed** |
| Radio amplifier multistage circuit: gain βDC (usually 90), find current through R4, VCE, load line | P1,P5,P6,P7,P8 | 5/9 | **Guaranteed** |
| Common-base / common-emitter BJT bias circuit sketches | P1,P2,P6,P7,P8,P9 | 6/9 | **Guaranteed** |
| Donor/acceptor impurity examples (give TWO of each) | P1,P2,P3,P9 | 4/9 | High-freq |
| Diode current via Shockley equation, IS=10⁻¹⁴ A, vF=+0.70V, vR=−0.70V, T=300K (P9 swaps T→400K) ★ | P3,P6,P9 | 3/9 | High-freq (+P8 variant with IS=10nA) |
| Voltage-divider bias: draw equivalent circuit, find VTH/RTH, estimate IC & VCE | P2,P5,P6,P7 | 4/9 | High-freq |
| Zener/voltage-regulator circuit: "input = 30 V DC, estimate output" ★ | P1,P2,P3,P5 | 4/9 | High-freq |
| "THREE excitation mechanisms in semiconductors" | P4,P6,P7,P9 | 4/9 | High-freq |
| Q-point circuit: β=100 (or 150), VBE=0.5V, VCC=15V — find IB, IC, IE/VCE + load line | P6,P7,P8 | 3/9 | Occasional (high side) |
| Fixed-bias circuit: "show the bias method is unstable" + load line (VBE=0.7V, P3 misprints 7V) | P1,P3,P9 | 3/9 | Occasional (high side) |
| Dark-activated relay / phototransistor, 100k pot ★ | P1,P2,P6 | 3/9 | Occasional (high side) |
| Base current 50 µA, 5V across RC → find β ★ | P6,P7,P8 | 3/9 | Occasional (high side) |
| "Silicon converts sunlight to electricity but wood cannot — explain why" ★ | P4,P6,P7 | 3/9 | Occasional (high side) |
| p-type semiconductor formation/doping (mark value varies 3–9) | P1,P4,P6,P9 (worded variants) | 4/9 | High-freq |
| Full-wave/bridge rectifier: describe operation + compute Idc, Vdc | P1(2009-style dup logic),P6,P9,P4 | 4/9 | High-freq |
| FET vs BJT: differences/advantages | most papers in some form | ~6/9 | **Guaranteed** |
| "Name any two common semiconductors" | P1,P3 | 2/9 | Occasional |
| LED 7-segment display decoding | P6,P7 | 2/9 | Occasional |

---

## 3. Ranked archetypes

### GUARANTEED (appear in 5–9 of 9 papers) — do these until they're reflex
1. β from IE & IB (almost every paper, always the same numbers: **IE = 2.8 mA, IB = 20 µA**).
2. Voltage-multiplier capacitor circuit (Vin = 10 or 12 V, "name it / explain / find voltage across capacitors").
3. Built-in potential barrier Vbi (three number-sets, one method).
4. BJT cutoff/saturation/active sketch + bias conditions.
5. Common-base/common-emitter circuit sketches.
6. Radio multistage amplifier (βDC ≈ 90, find R4 current, VCE, load line).
7. FET vs BJT differences/advantages.

### HIGH-FREQUENCY (3–4 of 9)
8. Diode current via Shockley equation (IS=10⁻¹⁴A, ±0.70V).
9. Voltage-divider bias (VTH/RTH, IC, VCE).
10. Zener/voltage regulator (30 V DC input).
11. "THREE excitation mechanisms."
12. Donor/acceptor impurity examples.
13. p-type semiconductor doping description.
14. Full-wave/bridge rectifier description + Idc/Vdc.

### OCCASIONAL (1–2 of 9) — revise last, don't over-invest
15. Fixed-bias instability + load line.
16. Q-point circuit (β=100/150, VBE=0.5V, VCC=15V).
17. Dark-activated relay.
18. Base current 50µA / RC=5V β question.
19. "Silicon vs wood" sunlight explanation.
20. LED 7-segment decoding, "name any two common semiconductors."

---

## 4. Worked solutions — every calculation/practical archetype

### 4.1 β from IE and IB ★ GUARANTEED (appears 8/9 — memorise this, it's free marks)
**As printed, every time:** *"Determine β (βdc) of a transistor if IE = 2.8 mA and IB = 20 µA."*

**Method:**
IE = IB + IC  ⟹  IC = IE − IB
βdc = IC / IB

**Substituting:**
IB = 20 µA = 0.02 mA
IC = 2.8 − 0.02 = **2.78 mA**
βdc = 2.78 / 0.02 = **139**

Write both IC and β — some markschemes give a mark for showing IC before β.

---

### 4.2 Built-in potential barrier Vbi — three variants seen across papers

**Formula (always the same):**
Vbi = (kT/q) · ln(NA·ND / ni²)

kT/q at a given T (this *is* the "thermal voltage" VT):
- At 300 K: VT ≈ 0.0259 V (25.9 mV)
- At 320 K: VT ≈ 0.0276 V
- At 400 K: VT ≈ 0.0345 V
(Compute directly from the constants sheet if you don't trust memory: VT = k·T/q.)

**Variant A** (P1, P3, P4, P9 — Silicon, T=300K): NA=10¹⁶ cm⁻³, ND=10¹⁷ cm⁻³, ni=1.5×10¹⁰ cm⁻³
```
NA·ND/ni² = (10^16 × 10^17) / (1.5×10^10)^2 = 10^33 / 2.25×10^20 = 4.44×10^12
ln(4.44×10^12) = 29.12
Vbi = 0.0259 × 29.12 ≈ 0.75 V
```

**Variant B** (P6, T=320K): NA=10²⁰ cm⁻³, ND=10¹⁷ cm⁻³, ni printed as 10²⁰ cm⁻³ **(⚠ ERROR — see below)**

**Variant C** (P1, P5, P8): NA=10¹⁹ cm⁻³, ND=10¹⁸ cm⁻³, ni printed as 10²⁰ cm⁻³ **(⚠ ERROR — see below)**

> **⚠ Typo/error flag — how to handle it for method marks:**
> In Variants B and C, the paper states **ni = 10²⁰ cm⁻³**. This is physically impossible — the intrinsic carrier concentration ni for Silicon at these temperatures is on the order of **10¹⁰ cm⁻³** (as correctly given in Variant A on the *same course's* other papers), and ni can never exceed the doping concentrations NA/ND in a normally-doped junction. If you plug in ni=10²⁰ literally, you get NA·ND/ni² < 1, giving **ln(negative-exponent number) → negative Vbi**, which is nonsensical (a pn junction cannot have a negative built-in potential).
> **What to do in the exam:** state explicitly, in one line, "ni = 10²⁰ cm⁻³ as printed is not physically consistent with a normally-doped Si junction; using the standard value ni = 1.5×10¹⁰ cm⁻³ for Si at this temperature instead."
> Then substitute the standard **ni = 1.5×10¹⁰ cm⁻³** and compute normally. This earns you method marks for recognising the error *and* for correct substitution — examiners marking by "method carried forward" will accept this, while a silently-wrong negative answer earns nothing.

**Variant B corrected** (NA=10²⁰, ND=10¹⁷, ni=1.5×10¹⁰, T=320K):
```
NA·ND/ni² = (10^20×10^17)/(2.25×10^20) = 4.44×10^16
ln(4.44×10^16) = 38.33
Vbi = 0.0276 × 38.33 ≈ 1.06 V
```

**Variant C corrected** (NA=10¹⁹, ND=10¹⁸, ni=1.5×10¹⁰, T=300K):
```
NA·ND/ni² = (10^19×10^18)/(2.25×10^20) = 4.44×10^16
ln(4.44×10^16) = 38.33
Vbi = 0.0259 × 38.33 ≈ 0.99 V
```

---

### 4.3 Diode current — Shockley equation ★ HIGH-FREQUENCY (3/9 identical, +1 variant)
**As printed** (P3, P6; P9 changes T to 400K): *"Consider a pn junction at T=300K in which IS=10⁻¹⁴ A. Find the diode current for forward bias vF=+0.70V and reverse bias vR=−0.70V. Which is smaller and why?"*

**Formula:** I = IS(e^(V/VT) − 1), VT = kT/q

**At T=300K, VT=0.0259V:**
```
Forward: 0.70/0.0259 = 27.03  → e^27.03 ≈ 5.6×10^11
I_F = 10^-14 × 5.6×10^11 ≈ 5.7×10^-3 A  ≈ 5.7 mA

Reverse: e^(-27.03) ≈ 1.8×10^-12 (negligible)
I_R = 10^-14 × (1.8×10^-12 − 1) ≈ −1×10^-14 A ≈ −IS (reverse saturation)
```
**Answer:** the reverse current is smaller — by ~11 orders of magnitude — because the exponential term collapses to ~0 under reverse bias, leaving only the tiny (fixed) saturation current IS; forward bias makes the exponential term dominate.

**P9's T=400K variant:** VT = 0.0345V → 0.70/0.0345=20.3 → e^20.3≈6.6×10⁸ → I_F ≈ 10⁻¹⁴×6.6×10⁸ ≈ **6.6 µA**. (Notice: same method, but at higher T the same forward voltage produces a *much smaller* current than at 300K, since VT grew — a good talking point if asked to "explain the effect of temperature.")

**P8's variant** (IS=10nA, V=0.7V, T=300K, "a silicon diode is forward biased..."): same method —
```
0.70/0.0259 = 27.03 → e^27.03 ≈ 5.6×10^11
I = 10^-8 × 5.6×10^11 ≈ 5.6×10^3 A
```
This is an unrealistically huge number for a real diode — a known quirk of the idealised Shockley equation with no series resistance. **Don't panic if your number looks absurd** — show the substitution correctly; the method is what's marked. (In a real circuit, series/bulk resistance would clamp this current to a sane value, but that refinement is outside this course's syllabus.)

---

### 4.4 Half-wave rectifier — Idc, Vdc (P9 style: 15V rms, 1kΩ load, ideal diode)
```
Vm = Vrms × √2 = 15 × 1.414 = 21.2 V
Vdc = Vm/π = 21.2/3.1416 ≈ 6.75 V
Idc = Vdc/RL = 6.75V / 1000Ω = 6.75 mA
```

---

### 4.5 Bridge (full-wave) rectifier — Idc, Vdc (2009-legacy style, structurally same question type as the "describe bridge rectifier" archetype in P1/P6/P9)
**As printed (2009 paper):** 4 diodes, each Rf=5Ω; transformer secondary 20V(rms), winding resistance Rs=10Ω.

**⚠ Data flag:** the paper does **not** state a load resistance RL. In a bridge rectifier, two diodes conduct in series at any instant, so the loop resistance is 2Rf + Rs = 20Ω, but without RL you cannot get a finite, sensible Idc from V=IR alone — as printed, the question is under-specified.

**How to handle in the exam:** write out the standard formulas (method marks are awarded for these regardless):
```
Vm = Vrms × √2 = 20 × 1.414 = 28.3 V
Vdc = (2Vm/π) − Idc(2Rf + Rs)
Idc = (2Vm/π) / (RL + 2Rf + Rs)
```
Then state explicitly: "RL is not given in the question; assuming [state your assumed value, e.g. RL = 0 i.e. diode+winding resistance only, or RL = 100Ω as a worked illustration]," and complete the arithmetic. If sitting this exact question live, flag it to the invigilator — it is genuinely incomplete as transcribed. For revision purposes, illustrate with RL=0 (worst case, current limited only by 2Rf+Rs):
```
Idc = (2×28.3/π) / 20 = 18.0/20 = 0.90 A
Vdc = 18.0 − 0.90×20 = 0
```
(RL=0 collapses Vdc to zero, which is why this only works as a *method* illustration — always state your RL assumption on the real paper.)

---

### 4.6 BJT bias-point calc with fully-given numeric values (2009 legacy — good practice template for the "find IB, IC, IE" family since it's the *only* one with all resistor values in the text, not buried in an image)
**Given:** R1=3k, R2=500Ω, R3=200k, β=100, VBE=0.7V, Vbb=5V, VCC=10V (base fed through R3 from Vbb, R2 is the emitter resistor, R1 the collector resistor).

**Base loop:** Vbb = IB·R3 + VBE + IE·R2, and IE = (β+1)IB
```
5 = IB(200,000) + 0.7 + IB(101)(500)
5 − 0.7 = IB(200,000 + 50,500)
4.3 = IB × 250,500
IB = 1.72×10^-5 A = 17.2 µA

IC = β·IB = 100 × 17.2µA = 1.72 mA
IE = IC + IB = 1.74 mA
```
**VCB:**
```
VC = VCC − IC·R1 = 10 − (1.72mA)(3k) = 10 − 5.15 = 4.85 V
VE = IE·R2 = (1.74mA)(500) = 0.87 V
VB = VE + VBE = 0.87 + 0.7 = 1.57 V
VCB = VC − VB = 4.85 − 1.57 = 3.28 V
```
Use this exact method for the "β=100/150, VBE=0.5V, VCC=15V" family in §3 item 16 — swap in whatever R1/R2/R3 values are printed in *your* sitting's figure (those values live inside the image and were not machine-readable from the .docx text; see §6).

---

## 5. Model theory answers (depth matched to marks)

### 5.1 "Describe how a p-type semiconductor is formed" — 2-mark vs 9-mark depth

**2-mark version** (short-answer sub-part):
"Start with intrinsic (pure) silicon and dope it with a trivalent (Group III) impurity such as boron or gallium. Each impurity atom has only three valence electrons, so when it bonds into the silicon lattice one covalent bond is left incomplete — a 'hole.' These impurity atoms are called acceptors, and the resulting material, rich in mobile positive holes, is p-type."

**9-mark version** (full theory sub-part, e.g. "describe the structure of semiconductors and how they can be converted to p-type"):
"Semiconductors such as silicon have four valence electrons and form a covalent crystal lattice where each atom bonds to four neighbours, filling the valence band and leaving the conduction band empty at 0K — this is why pure (intrinsic) semiconductors behave as poor conductors at low temperature. At room temperature, thermal energy excites a small number of electrons across the energy gap into the conduction band, leaving behind holes in the valence band; in an intrinsic semiconductor the electron and hole concentrations are equal (n = p = ni).

To convert this material to p-type, it is doped with a trivalent (Group III) impurity — boron, gallium, or indium. Each dopant atom substitutes for a silicon atom in the lattice but supplies only three valence electrons, so one of its four covalent bonds remains incomplete. This vacancy readily accepts an electron from a neighbouring bond, which is equivalent to the hole migrating through the lattice — hence these impurities are called 'acceptors.' Because each acceptor atom contributes one mobile hole without contributing a mobile electron, holes become the majority carrier and electrons the minority carrier: p >> n. The acceptor atoms themselves, having captured an electron, become fixed negative ions embedded in the lattice, but the material as a whole remains electrically neutral since the negative ion charge is balanced by the net positive mobile charge in holes. The Fermi level shifts down, closer to the valence band, reflecting the abundance of holes. Common industrial doping techniques for achieving this include diffusion (heating the wafer in the presence of a gaseous or solid dopant source so atoms diffuse into the crystal), ion implantation (accelerating dopant ions into the wafer surface under an electric field for precise, low-temperature control), and alloying/grown-junction methods (melting a small pellet of dopant onto the silicon surface so it recrystallises with the dopant incorporated)."

Apply the same depth-scaling logic to any recurring theory prompt: identify the keyword mark allocation (1–2 marks = one defining sentence; 4–6 marks = definition + mechanism + one example/diagram reference; 8–9 marks = full explanation with structure, mechanism, and at least one applied/technique detail).

---

### 5.2 "Explain the formation of the depletion layer / barrier potential in a pn junction" — GUARANTEED, appears with 3–5 mark weight repeatedly

**Model answer (mid-depth, ~4 marks):**
"When p-type and n-type materials are joined, the large concentration gradient of holes (high in p, near-zero in n) and electrons (high in n, near-zero in p) drives diffusion across the junction: holes diffuse from p into n, and electrons diffuse from n into p. As they cross, they recombine with the majority carriers on the other side, removing free carriers near the junction and leaving behind the fixed, uncompensated dopant ions — negative acceptor ions on the p-side, positive donor ions on the n-side. This region, depleted of free charge carriers, is the **depletion layer**. The exposed ion charges set up an internal electric field pointing from n to p, which opposes further diffusion of majority carriers. Diffusion continues until this field is strong enough to exactly balance it — at equilibrium, the resulting potential difference across the depletion region is the **barrier potential (built-in potential, Vbi)**, typically ~0.7V for silicon at room temperature."

---

### 5.3 "State the biasing conditions for BJT cutoff / saturation / active" — GUARANTEED (6/9)

**Model answer:**
| Region | Base-emitter junction | Base-collector junction | Result |
|---|---|---|---|
| Cutoff | Reverse-biased (or 0V) | Reverse-biased | IB≈0, IC≈0 — transistor OFF, acts as open switch |
| Active (linear) | Forward-biased | Reverse-biased | IC = βIB, transistor amplifies |
| Saturation | Forward-biased | Forward-biased | IC ≈ IC(sat) = VCC/RC, transistor fully ON, acts as closed switch |

---

### 5.4 "Compare FET and BJT" — GUARANTEED

**Model answer (4 marks worth — pick any four):**
1. BJT is a current-controlled device (IB controls IC); FET is voltage-controlled (VGS controls ID).
2. BJT has low input impedance (junction is forward-biased, draws base current); FET has very high input impedance (gate is reverse-biased/insulated, draws negligible gate current).
3. BJT is bipolar — conduction uses both electrons and holes; FET is unipolar — conduction uses only majority carriers.
4. FETs generally have lower switching speed sensitivity to charge storage effects and are less noisy at low currents than BJTs (or: BJTs are faster switchers than FETs in this course's stated convention — cross-check with your lecture notes, sources differ).
5. FETs have better thermal stability (negative temperature coefficient of ID at high currents) vs BJT thermal runaway risk.

---

## 6. Figure-dependent questions — practice from the original documents

Text extraction pulled all *wording* and any numbers embedded as text, but **resistor values, circuit topology, and waveform shapes drawn inside embedded images could not be read** by this tool. You must open the original `.docx`/`.pdf` files directly and practice these by eye:

- **All "Determine the transistor currents IB, IC, IE / draw the load line and Q-point" questions** where R1, R2, R3, RC, RE values are shown inside a circuit diagram (appears in nearly every paper, Q3 or Q5 territory) — the β/VBE/VCC values are usually printed in the text (captured above), but resistor values are in the image.
- **Radio amplifier multistage circuits** (§3 item 6) — R2/R4 values are in the figure.
- **Voltage-divider bias circuits** (§3 item 9) — R1, R2, RC, RE values are in the figure.
- **Voltage multiplier/quadrupler capacitor circuits** (§3 item 2) — you need to see the actual diode/capacitor arrangement to correctly trace current paths and label polarities.
- **Dark-activated relay** — need the actual phototransistor + relay + 100k pot schematic to describe operation correctly.
- **Zener/voltage-regulator limiter circuits** — need to see whether it's series or shunt regulation, and Zener orientation.
- **Load-line sketches generally** — you cannot practice drawing a load line without the actual VCC, RC values from the figure.
- **Waveform-sketch questions** (clipper/clamper/rectifier outputs) — need the original input waveform shown in the figure to sketch the correct output.

**Action:** before your final week of revision, open every `.docx` file in `PHYS_120/` in Word and copy out (or photograph) every numbered figure into a single reference sheet, so you have all component values in one place without hunting through 11 files.

---

## 7. Week-by-week study sequence
*(Today: 14 July 2026 → Finals: mid-October 2026 ≈ 13 weeks available. Plan below uses 10 weeks of build + 3 weeks buffer/timed practice; adjust start date to your own calendar.)*

**Week 1 — Foundations: semiconductor physics**
Energy bands/bandgap, intrinsic vs extrinsic semiconductors, doping (n-type/p-type), excitation mechanisms, negative temperature coefficient of resistance, "silicon vs wood" explanation. These underlie everything else — do not skip ahead.
→ Memorise §5.1 and §5.2 model answers.

**Week 2 — pn junction & diode theory**
Depletion layer formation, barrier potential (qualitative), diode I/V characteristics (Si vs Ge), threshold/breakdown voltage, forward/reverse bias behaviour, diode fabrication methods (grown junction, alloying).
→ Drill built-in potential Vbi calculation (§4.2) until automatic — all 3 variants, including the ni-error handling.

**Week 3 — Diode calculations & rectifiers**
Shockley equation current calc (§4.3), half-wave rectifier (§4.4), full-wave/bridge rectifier operation + Idc/Vdc (§4.5), filter capacitors, ripple.
→ Practice describing bridge rectifier operation from memory (recurring GUARANTEED theory item).

**Week 4 — Diode applications**
Zener diode regulation (§3 item 10), clippers/clampers, voltage multipliers (§4 item 2 — GUARANTEED, practice the actual figure from originals per §6), LED operation & 7-segment decoding.

**Week 5 — BJT fundamentals**
Transistor structure (NPN/PNP), current relations (IE=IB+IC, β=IC/IB — §4.1, GUARANTEED), operating regions cutoff/saturation/active (§5.3), CB/CE/CC configurations and their symbol circuits.

**Week 6 — BJT biasing I**
Fixed-bias circuit (instability proof, §3 item 15), collector-feedback bias, load-line construction and Q-point estimation using the fully-worked template in §4.6.

**Week 7 — BJT biasing II**
Voltage-divider bias (§3 item 9 — equivalent circuit, VTH/RTH, IC/VCE), the "β=100/150,VBE=0.5V,VCC=15V" Q-point family (§3 item 16). Practice these using actual resistor values from original figures per §6.

**Week 8 — Multistage amplifiers & practical circuits**
Radio amplifier multistage gain problems (§3 item 6, GUARANTEED — practice both the βDC=90 and βDC=85 versions), dark-activated relay (§3 item 17), base-current-50µA β question (§3 item 18).

**Week 9 — FETs**
JFET structure and operation (n-channel, VGS bias, transfer curve IDSS/Vp), E-MOSFET drain curves, FET vs BJT comparison (§5.4 — GUARANTEED), FET biasing circuits.

**Week 10 — Op-amps & feedback (legacy-paper topic, low frequency in modern set but cheap marks if it resurfaces)**
Golden rules of ideal op-amps, inverting amplifier gain derivation, op-amp integrator, negative feedback gain formula (A, β → closed-loop gain).

**Week 11 — Consolidation & the figure gap**
Go through §6 checklist: open every original paper, extract every circuit diagram's actual component values into one reference sheet. Redo every GUARANTEED and HIGH-FREQUENCY calculation using real figure values instead of the placeholder method shown here.

**Week 12 — Timed past paper 1**
Sit P4 (Dec 2023) or P9 (Dec 2025) — both are recent, full-length, well-formed papers — under strict 2-hour exam conditions. Mark yourself against §4/§5. Identify weak archetypes.

**Week 13 — Timed past paper 2 + targeted repair**
Sit a second full paper (P6 Aug 2024 or P7 Mar 2025) under exam conditions. Spend remaining days before the exam only on whatever archetype you missed marks on — do not re-study material you already have solid.
