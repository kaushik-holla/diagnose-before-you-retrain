"""
Step 1 of Guided Build: Evaluation, Calibration, and Cost Metrics (metrics.py).

Implements:
- ROC-AUC (+ bootstrap 95% CI)
- Brier score (+ Murphy 1973 reliability / resolution / uncertainty decomposition)
- Expected Calibration Error (ECE) with equal-width and equal-mass binning
- Reliability diagram curve statistics
- Business decision cost per 1,000 decisions at threshold t
- Optimal Bayes decision threshold t* = c_FP / (c_FP + c_FN) and brute-force empirical check
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Literal

import numpy as np


@dataclass(frozen=True)
class MetricWithCI:
    """Point estimate with bootstrap 95% confidence interval."""

    value: float
    ci_low: float
    ci_high: float


# TODO (Step 1): We will implement and walk through:
# - optimal_cost_threshold(cost_fp, cost_fn)
# - decision_cost_per_1k(y_true, y_prob, threshold, cost_fp, cost_fn)
# - brute_force_optimal_threshold(y_true, y_prob, cost_fp, cost_fn)
# - compute_ece(y_true, y_prob, n_bins=15, scheme="equal_width")
# - reliability_curve_table(y_true, y_prob, n_bins=15, scheme="equal_width")
# - brier_decomposition(y_true, y_prob, n_bins=15)
# - bootstrap_metric(y_true, y_prob, metric_fn, n_boot=200, rng=...)

