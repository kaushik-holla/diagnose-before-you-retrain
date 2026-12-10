# Diagnose Before You Retrain (`dbyr`)

**Retrain, Recalibrate, or Neither? Diagnosing Silent Model Degradation in Binary Classifiers**

A reproducible, scikit-learn-native walkthrough demonstrating why blindly retraining a degraded classifier often makes business cost *worse* — and how a 5-check priority diagnostic waterfall (**inputs → ranking → threshold → base rate → calibration (overall & $\ge t^*$) → do nothing**) identifies the right intervention before touching model weights.

---

## End-to-End Notebook Walkthrough

Start with [`notebooks/01_end_to_end_walkthrough.ipynb`](notebooks/01_end_to_end_walkthrough.ipynb), which runs top-to-bottom with fixed seeds (`SEED = 2026`) on the **UCI Default of Credit Card Clients** dataset (ID `350`, CC BY 4.0) plus a real multi-year temporal epilogue on **US Census `ACSIncome`** (CA 2014 → 2018 via `folktables`):

- **Stages 1–4 (Setup & Baseline):** Data hygiene, stratified `50 / 10 / 10 / 30` splits, domain feature engineering, Logistic Regression vs. `HistGradientBoostingClassifier`, Platt vs. Isotonic calibration, and pre-deployment scorecard at $t^* = 0.20$ (`COST_FP = 1`, `COST_FN = 4`).
- **Stage 5 (Monitoring & Noise Bands):** 200 stationary null bootstraps (`n = 2,000`/month) strictly from the pre-deployment `test` split (zero peeking at `prod_pool`) to derive risk-team capacity (`833`/month) and empirical 5th–95th noise bands + ECE noise floors across 10/15/20 equal-width and equal-mass bins, with KS and scale checks across all raw numeric features.
- **Stage 6 (12-Month Incident Replay):** Reproducible, 200-rerun-verified incidents covering a false alarm (M3), pipeline unit bug (M4), economic shock / label shift (M5), high-score-tier calibration drift (M6), cost regime shift (M8), and slow concept drift + monthly recalibration masking (M9–M12).
- **Stage 7 (`diagnose()` & Regret vs. Oracle):** Compares targeted responses against both recent-only (`2k`) and 6-month rolling-window (`12k`) blind retraining across strictly disjoint holdout pools (reporting mean ± SE regret), plus a 1/2/3-month recalibration history-window ablation.
- **Stage 8 (Real-World Epilogue & Results):** Multi-year `ACSIncome` validation (`2014 → 2018`) and programmatic export of all exact metrics to [`RESULTS.md`](RESULTS.md) and figures to [`figures/`](figures/).

## Key Results & Artifacts

- **Presentation slides (PyData Global 2026):** [`slides/Retrain-Recalibrate-or-Neither_PyData-Global-2026.pdf`](slides/Retrain-Recalibrate-or-Neither_PyData-Global-2026.pdf)
- **Slide-ready metrics:** [`RESULTS.md`](RESULTS.md)
- **Saved figures:** [`figures/`](figures/)
- **Dataset documentation & attributions:** [`DATA.md`](DATA.md)

## Quick Start

```bash
pip install -r requirements.txt
jupyter notebook notebooks/01_end_to_end_walkthrough.ipynb
```

## Disclaimers & Attribution

All experiments use public open datasets (UCI Machine Learning Repository ID `350`, CC BY 4.0; US Census Bureau ACS PUMS via `folktables`). *This product uses the Census Bureau Data API but is not endorsed or certified by the Census Bureau.* See [`DATA.md`](DATA.md) for full citations, licensing, and governance notes.
