# Dataset Documentation & Hygiene (`DATA.md`)

All experiments in this repository use public open datasets with permissive academic/open-source terms. No proprietary or employer data is used.

---

## 1. Primary Dataset: UCI Default of Credit Card Clients (`id=350`)
- **Source URL:** https://archive.ics.uci.edu/dataset/350/default+of+credit+card+clients
- **Dataset DOI:** `10.24432/C55S3H`
- **License:** Creative Commons Attribution 4.0 International (CC BY 4.0)
- **Citation:** I. Yeh, Che-hui Lien (2009). *The comparisons of data mining techniques for the predictive accuracy of probability of default of credit card clients.* Expert Systems with Applications. DOI: `10.1016/j.eswa.2007.12.020`
- **Loader:** `ucimlrepo.fetch_ucirepo(id=350)` (cached locally under gitignored `data/`).
- **Description:** 30,000 credit card clients in Taiwan (April–September 2005 statements and payments; October 2005 default target `default.payment.next.month`, base rate `22.12%`).
- **Governance note:** In regulated credit underwriting (e.g., ECOA / Fair Lending), protected attributes such as `SEX`, `MARRIAGE`, and `AGE` are excluded from decisioning models. Here we retain the full public UCI feature set so the focus remains on post-deployment monitoring and diagnosis.
- **Simulation note:** Because the dataset has no native timestamps, production months are simulated by resampling batches of 2,000 cardholders from a held-out 30% production pool with a 1-month label delay.

---

## 2. Epilogue Dataset: US Census ACS PUMS via `folktables`
- **Package:** [`folktables`](https://github.com/socialfoundations/folktables) (MIT License, Ding et al., NeurIPS 2021).
- **Underlying Data:** US Census Bureau American Community Survey (ACS) Public Use Microdata Sample (PUMS).
- **Task:** `ACSIncome` (predicting whether an individual's income exceeds \$50,000).
- **Protected Attributes Dropped:** `SEX` and `RAC1P` are explicitly excluded from the model feature matrix before training and evaluation.
- **Caching & Git Policy:** Raw Census PUMS files are downloaded on demand into `data/` (gitignored) and are **never committed** to the repository.
- **Attribution:** *This product uses the Census Bureau Data API but is not endorsed or certified by the Census Bureau.*
