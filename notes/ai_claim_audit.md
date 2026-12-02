# AI Comparison Claim Audit

This audit checks **seven specific factual claims** extracted verbatim from the AI assistant's comparison response (`notes/ai_comparison_response.md`) against the two official source PDFs:
- **SAMPADA:** `data/raw/1795441356_sampadaanaemiafinalpdf20_11_26.pdf`
- **NFHS-5:** `data/raw/NFHS-5_INDIA_REPORT.pdf`

---

## Claim 1 — NFHS-5 Blood Collection and Instrument
- **Exact claim:** `"Capillary blood (single-drop finger-prick; heel-prick for young infants)"` and `"Portable point-of-care HemoCue Hb 201+ photometer"`
- **Verdict:** **SUPPORTED**
- **Evidence from official source:** NFHS-5 PDF p. 39 (printed p. 4) states: *"Blood samples were drawn from a drop of blood taken from a finger prick (or a heel prick for children age 6-11 months) and collected in a microcuvette. Haemoglobin analysis was conducted on-site with a battery-operated portable HemoCue Hb 201+ analyser."*
- **Reason for verdict:** Both the blood source (finger-prick; heel-prick for 6–11-month children) and exact instrument (portable HemoCue Hb 201+ analyser) match the official NFHS-5 report.

---

## Claim 2 — SAMPADA Sample Size and Geographic Coverage
- **Exact claim:** `">81,000 households, >200,000 individuals, and >1.7 lakh blood samples across 183 districts in 35 States/UTs; multistage stratified cluster sampling powered for national and state-level estimates"`
- **Verdict:** **SUPPORTED**
- **Evidence from official source:** SAMPADA PDF p. 3 (printed p. 1) states: *"SAMPADA analyzed over 1.7 lakh blood samples"* and *"SAMPADA was implemented using a multistage stratified cluster sampling design to provide national and state-level estimates of anemia prevalence along with comprehensive data on diet, anthropometry, nutritional biomarkers and other relevant indicators collected from over 2,00,000 individuals of all age and physiological groups across 183 districts, 35 states and union territories, and more than 81,000 households"*.
- **Reason for verdict:** Every figure and design detail matches the official SAMPADA fact sheet verbatim.

---

## Claim 3 — NFHS-5 Household and District Coverage
- **Exact claim:** `"636,699 households across 707 districts in all States/UTs; powered for district-level estimates (men's anaemia tested in the state-module subsample)"`
- **Verdict:** **SUPPORTED**
- **Evidence from official source:** NFHS-5 PDF p. 36 (printed p. 1) states fieldwork *"gathered information from 636,699 households, 724,115 women, and 101,839 men"* across *"707 districts as on March 31st 2017"*; PDF p. 37 (printed p. 2) states *"NFHS-5 provides information for 707 districts, 28 states, and 8 union territories"*; PDF p. 39 (printed p. 4) states *"men age 15-54 (in the state module subsample of households)"*.
- **Reason for verdict:** All counts and sampling-scope details are directly confirmed in NFHS-5 Chapter 1.

---

## Claim 4 — NFHS-5 Men's Anaemia Prevalence
- **Exact claim:** `"men 15–49 yrs (25.0%)"`
- **Verdict:** **PARTIALLY SUPPORTED**
- **Evidence from official source:** NFHS-5 PDF p. 419 (printed p. 384) states in narrative text: *"Fifty-seven percent of women and 25 percent of men age 15-49 in India are anaemic"*, whereas Table 10.23.2 on PDF p. 469 (printed p. 434) reports **`25.1%`** for men aged 15–49 (and **`25.7%`** for total men aged 15–54).
- **Reason for verdict:** The rounded figure `25%` appears in the narrative text, but writing `25.0%` with one decimal place is imprecise because the official table reports `25.1%` for age 15–49.

---

## Claim 5 — SAMPADA Children 5–9 Years Prevalence
- **Exact claim:** `"Children 5–9 yrs (31%)"`
- **Verdict:** **PARTIALLY SUPPORTED**
- **Evidence from official source:** SAMPADA Table 1 on PDF p. 5 (printed p. 3) reports **`31.3% (95% CI: 28.7–33.9)`** for children aged 5 to 9 years.
- **Reason for verdict:** The AI response rounds `31.3%` down to `31%` while reporting one-decimal precision for every adjacent group (`41.8%`, `46.3%`, `22.8%`, `55.9%`).

---

## Claim 6 — NFHS-5 Diagnostic Thresholds and Adjustments
- **Exact claim:** `"NFHS-5 (WHO 2011): Applied <11.0 g/dL uniformly to children 6–59 months and all pregnant women regardless of trimester, <12.0 g/dL to non-pregnant women (15–49), and <13.0 g/dL to men (15–49), with altitude and smoking adjustments."`
- **Verdict:** **PARTIALLY SUPPORTED**
- **Evidence from official source:** NFHS-5 Table 10.12 (PDF p. 443 / printed p. 408) uses `<11.0 g/dl` for children 6–59 months; Table 10.23.1 (PDF p. 467 / printed p. 432) uses `<12.0 g/dl` for non-pregnant women and `<11.0 g/dl` for pregnant women; Table 10.23.2 (PDF p. 469 / printed p. 434) uses `<13.0 g/dl` for men; and all three tables cite **CDC (1998)** formulas for altitude (>1,000 m) and smoking adjustments. Note also that NFHS-5 PDF p. 419 (printed p. 384) contains a typesetting swap (`<11.0` for non-pregnant, `<12.0` for pregnant) in its summary box.
- **Reason for verdict:** The cut-offs (`<12.0 g/dL` non-pregnant women, `<11.0 g/dL` pregnant women and children 6–59 months, `<13.0 g/dL` men) and altitude/smoking adjustments match NFHS-5's tables, but NFHS-5 does not explicitly cite "WHO (2011)" in Chapter 10.8 (it cites **CDC 1998** specifically for the altitude and smoking adjustment formulas, not as the haemoglobin threshold guideline).

---

## Claim 7 — Causal Attribution of Prevalence Differences to Capillary Overestimation
- **Exact claim:** `"Switching from capillary blood/HemoCue 201+ to venous blood/automated analysers removes capillary overestimation, which mechanically lowers measured anaemia prevalence (most visibly in young children, 67.1% vs. 41.8%, and pregnant women, 52.2% vs. 43.6%)."`
- **Verdict:** **PARTIALLY SUPPORTED**
- **Evidence from official source:** The cited prevalence numbers match the official tables (NFHS-5 children 6–59m `67.1%` on PDF p. 443 vs. SAMPADA 12–59m `41.8%` on PDF p. 5; NFHS-5 pregnant women `52.2%` on PDF p. 467 vs. SAMPADA pregnant women `43.6%` on PDF p. 6). SAMPADA PDF pp. 3–4 and p. 7 note that venous automated analysers offer greater accuracy and reproducibility than point-of-care devices and that estimates are lower than earlier national surveys.
- **Reason for verdict:** While the underlying numbers and methodological differences are factual, attributing the observed difference *mechanically* to capillary overestimation alone is an **interpretation**—the SAMPADA fact sheet does not quantify how much of the gap comes from blood/instrument differences versus WHO (2024) cut-offs, age-bracket exclusion (6–11m), sampling differences, or true temporal change.
