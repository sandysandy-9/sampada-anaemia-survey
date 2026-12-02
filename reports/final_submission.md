# Fellowship Assignment: SAMPADA 2023–25 Anaemia Survey Analysis

## 1. What I did
I extracted, audited, and visualized state-level anaemia prevalence among non-pregnant, non-lactating (NPNL) women aged 15–49 years from ICMR–NIN's SAMPADA 2023–25 fact sheet, and compared its methodology with NFHS-5 (2019–21) to explain why the two surveys cannot be directly compared.

## 2. Steps
1. Downloaded unmodified official PDFs for SAMPADA (`data/raw/1795441356_sampadaanaemiafinalpdf20_11_26.pdf`) and NFHS-5 (`data/raw/NFHS-5_INDIA_REPORT.pdf`).
2. Rendered the sideways SAMPADA annexure tables (PDF pages 15–18, printed pages 13–16) and rotated them upright for visual inspection.
3. Extracted `WRA (15–49 years) (NPNL) % (95% CI)` for all 35 listed States/UTs plus India into `data/processed/sampada_women_state_data.csv`, and audited `pdfplumber` output in `outputs/extraction_audit.csv`.
4. Built a ranked horizontal bar chart (`outputs/sampada_women_state_chart.png`) and a reproducible notebook (`notebooks/sampada_anaemia_analysis.ipynb`).
5. Documented the SAMPADA vs. NFHS-5 method comparison (`notes/survey_method_comparison.md`), audited an AI comparison response (`notes/ai_comparison_response.md`, `notes/ai_claim_audit.md`), and wrote a public explainer (`reports/public_explainer.md`).

## 3. Results
- **Extraction audit:** **44 cells** were checked across India and 10 target states (`State/UT`, `Prevalence_percent`, `CI_lower`, `CI_upper`). After orientation-aware reversal of `pdfplumber` strings, **43 cells matched** and **1 cell was wrong**: `Uttar Pradesh` was extracted as `Pradesh anaemiaUttar` because the official PDF itself prints `anaemiaUttar Pradesh` (PDF p. 18) and `pdfplumber` reversed the wrapped lines. Zero cells remain unverified.
- **Verified headline figures:** India national prevalence is **55.9% (95% CI: 53.6–58.2%)**; Tamil Nadu is **52.8% (95% CI: 47.9–57.6%)**.
- **Chart:** [sampada_women_state_chart.png](../outputs/sampada_women_state_chart.png) ranks all 35 States/UTs (Manipur is absent from the source table) with 95% CI error bars, highlights Tamil Nadu, and plots India as a separate reference line.
- **AI claim audit:** Seven claims from an AI comparison response were audited against the official PDFs: **3 were SUPPORTED** (NFHS-5 finger/heel-prick HemoCue Hb 201+; SAMPADA sample size/183 districts; NFHS-5 636,699 households/707 districts) and **4 were PARTIALLY SUPPORTED** (imprecise rounding of NFHS-5 men 25.0% vs. 25.1% and SAMPADA children 5–9 years 31% vs. 31.3%; citing WHO 2011 where NFHS-5 cites CDC 1998 for altitude/smoking adjustments; and attributing lower prevalence mechanically to capillary overestimation, which is an unquantified interpretation).
- **Public explainer:** [public_explainer.md](public_explainer.md) summarizes the chart, key numbers, and why SAMPADA and NFHS-5 cannot be read as a temporal trend.

## 4. Optional extra
Completed [confidence_interval_interpretation.md](../notes/confidence_interval_interpretation.md), identifying overlapping 95% CIs (e.g., Tamil Nadu 47.9–57.6% with Maharashtra 47.7–57.3%, Delhi 42.3–62.7%, Telangana 45.1–62.8%, and India 53.6–58.2%) without claiming equality or running unsupported significance tests.

## 5. What I learned and what I'd change
Rotated PDF tables can silently reverse or merge strings in automated extractors—even revealing source-document typos like `anaemiaUttar Pradesh`—so visual verification against rendered page images is indispensable. Next time, I would also build an automated bounding-box overlay check for all 35 States/UTs rather than auditing only the 10-state subset in `extraction_audit.csv`.

## 6. AI-use note
Automated table extraction used `pdfplumber`, page rendering used `pypdfium2` and `Pillow`, and analysis/charting used `pandas` and `matplotlib`. An AI assistant generated the comparison text in `notes/ai_comparison_response.md` and assisted with scripting and drafting. Every extracted number, method comparison detail, and AI claim verdict was manually verified against the rendered SAMPADA page images and official NFHS-5 and SAMPADA PDFs.
