# Diagnose Before You Retrain (`dbyr`)

**Retrain, Recalibrate, or Neither? Diagnosing Silent Model Degradation in Binary Classifiers**

A reproducible, scikit-learn-native walkthrough demonstrating why blindly retraining a degraded classifier often makes business cost *worse* — and how an ordered 5-step diagnostic check (**inputs → base rate → calibration (overall & $\ge t^*$) → threshold → ranking**) identifies the right intervention before touching model weights.

---

## End-to-End Notebook Walkthrough

Start with [`notebooks/01_end_to_end_walkthrough.ipynb`](notebooks/01_end_to_end_walkthrough.ipynb), which runs top-to-bottom with fixed seeds (`SEED = 2026`) on the **UCI Default of Credit Card Clients** dataset (ID `350`, CC BY 4.0) plus a real multi-year temporal epilogue on **US Census `ACSIncome`** (CA 2014 → 2018 via `folktables`):

- **Stages 1–4 (Setup & Baseline):** Data hygiene, stratified `50 / 10 / 10 / 30` splits, domain feature engineering, Logistic Regression vs. `HistGradientBoostingClassifier`, Platt vs. Isotonic calibration, and pre-deployment scorecard at $t^* = 0.20$ (`COST_FP = 1`, `COST_FN = 4`).
- **Stage 5 (Monitoring & Noise Bands):** 200 stationary null replays (`n = 2,000`/month) to derive risk-team capacity (`824`/month) and empirical 5th–95th noise bands + ECE noise floors across 10/15/20 equal-width and equal-mass bins.
- **Stage 6 (12-Month Incident Replay):** Reproducible, 200-rerun-verified incidents covering a false alarm (M3), pipeline unit bug (M4), economic shock / label shift (M5), high-score-tier calibration drift (M6), cost regime shift (M8), and slow concept drift + monthly recalibration masking (M9–M12).
- **Stage 7 (`diagnose()` & Regret vs. Oracle):** Compares targeted responses against blind retraining across strictly disjoint holdout pools, plus a 1/2/3-month recalibration history-window ablation.
- **Stage 8 (Real-World Epilogue & Results):** Multi-year `ACSIncome` validation (`2014 → 2018`) and programmatic export of all exact metrics to [`RESULTS.md`](RESULTS.md) and figures to [`figures/`](figures/).

## Key Results & Artifacts

- **Slide-ready metrics:** [`RESULTS.md`](RESULTS.md)
- **Saved figures:** [`figures/`](figures/)
- **Dataset documentation & attributions:** [`DATA.md`](DATA.md)

## Quick Start

```bash
pip install -e ".[dev]"
jupyter notebook notebooks/01_end_to_end_walkthrough.ipynb
```

## Disclaimers & Attribution

All experiments use public open datasets (UCI Machine Learning Repository ID `350`, CC BY 4.0; US Census Bureau ACS PUMS via `folktables`). *This product uses the Census Bureau Data API but is not endorsed or certified by the Census Bureau.* See [`DATA.md`](DATA.md) for full citations, licensing, and governance notes.
