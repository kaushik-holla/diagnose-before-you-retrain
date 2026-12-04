"""
Step 3 of Guided Build: Models and Reference Calibration (models.py).

Implements:
- Primary HistGradientBoostingClassifier + LogisticRegression baseline
- Held-out post-hoc probability calibration (Platt sigmoid and Isotonic regression)
- Clean predict_proba wrapper that preserves raw vs calibrated probabilities
"""

from __future__ import annotations

# TODO (Step 3): We will implement CalibratedModelBundle and fitting helpers.

