# SAMPADA 2023–25 Anaemia Survey Analysis

Public-health data analysis and verification project examining state-level anaemia prevalence among non-pregnant, non-lactating (NPNL) women aged 15–49 years in India from the **ICMR–NIN SAMPADA 2023–25** fact sheet, and documenting why its estimates cannot be directly compared with **NFHS-5 (2019–21)**.

## Key Figures (`WRA 15–49 years, NPNL`)
- **India (National Reference):** **55.9%** (95% CI: 53.6–58.2%)
- **Tamil Nadu:** **52.8%** (95% CI: 47.9–57.6%)
- **Range across 35 listed States/UTs:** **29.1%** (Kerala) to **81.2%** (Andaman & Nicobar Islands); Manipur is not listed in the SAMPADA annexure table.
- **Extraction Audit:** 44 cells checked across India and 10 target states; 43 matched after orientation-aware `pdfplumber` reversal and **1** (`Uttar Pradesh`, printed as `anaemiaUttar Pradesh` on PDF p. 18) required manual correction; **0** unverified cells.

## Chart Preview
![SAMPADA Women Anaemia State Chart](outputs/sampada_women_state_chart.png)

## Methodology Summary
SAMPADA (2023–25) and NFHS-5 (2019–21) differ across blood collection (venous vs. capillary finger/heel-prick), haemoglobin measurement (automated laboratory analysers within 4–6 hours vs. portable point-of-care HemoCue Hb 201+), WRA population definition (NPNL-only vs. pooled pregnant, breastfeeding, and neither), diagnostic thresholds (WHO 2024 vs. NFHS-5 thresholds with CDC 1998 altitude/smoking adjustments), and sampling scope (183 districts vs. 707 districts). Consequently, differences between the two surveys cannot be interpreted as a real increase or decrease over time. See [`notes/survey_method_comparison.md`](notes/survey_method_comparison.md).

## Official Sources
1. **ICMR–NIN SAMPADA Fact Sheet (2023–25):** *Anaemia & Micronutrient Deficiencies Across the Life Course in India: Fact Sheets* — [`data/raw/1795441356_sampadaanaemiafinalpdf20_11_26.pdf`](data/raw/1795441356_sampadaanaemiafinalpdf20_11_26.pdf) (accessed 2026-12-02).
2. **NFHS-5 India Report (2019–21):** IIPS & ICF, *National Family Health Survey (NFHS-5), 2019–21: India*, Vol. I — [`data/raw/NFHS-5_INDIA_REPORT.pdf`](data/raw/NFHS-5_INDIA_REPORT.pdf) (accessed 2026-12-02).
3. **WHO (2024) Guideline:** *Guideline on haemoglobin cutoffs to define anaemia in individuals and populations* — https://www.who.int/publications/i/item/9789240088542.

## Repository Structure
- `data/raw/` — Unmodified official source PDFs.
- `data/processed/sampada_women_state_data.csv` — Verified `WRA (15–49 years) (NPNL) % (95% CI)` dataset (India + 35 States/UTs).
- `outputs/extraction_audit.csv` — Cell-level audit of `pdfplumber` extraction against rendered PDF page images.
- `outputs/sampada_women_state_chart.png` — Ranked horizontal bar chart of 35 States/UTs with 95% CIs.
- `notebooks/sampada_anaemia_analysis.ipynb` — Reproducible notebook loading the verified CSV and regenerating the chart.
- `notes/survey_method_comparison.md` — Source-verified comparison of SAMPADA and NFHS-5 methods.
- `notes/ai_comparison_response.md` & `notes/ai_claim_audit.md` — Verbatim AI comparison output and 7-claim source audit.
- `notes/confidence_interval_interpretation.md` — Descriptive interpretation of overlapping 95% CIs.
- `reports/public_explainer.md` — ~200-word public-facing explainer.
- `reports/final_submission.md` — Final fellowship summary report.
- `scripts/extract_and_audit.py` & `scripts/generate_chart.py` — Supporting Python scripts.

## Installation & Reproducing the Notebook
```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m jupyter nbconvert --to notebook --execute --inplace notebooks/sampada_anaemia_analysis.ipynb
```
