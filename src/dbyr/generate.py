"""
Step 2 of Guided Build: Synthetic Data Generator (generate.py).

Implements the 8-feature binary classification data generating process (DGP):
- x1..x3: Correlated Gaussians (shared covariance Sigma)
- x4: Log-normal spend/amount (skewed; sensitive to unit-scale breaks)
- x5: Poisson count (sensitive to null->0 pipeline breaks)
- x6: 4-level categorical segment (population shift knob)
- x7: Binary flag
- x8: Pure noise control feature (zero weight in reference DGP)
"""

from __future__ import annotations

from dataclasses import dataclass
import pandas as pd


FEATURE_COLUMNS = ["x1", "x2", "x3", "x4", "x5", "x6", "x7", "x8"]


@dataclass
class ReferenceSplits:
    """Reference dataset splits drawn from the stationary reference distribution."""

    train: pd.DataFrame
    cal: pd.DataFrame
    val: pd.DataFrame
    intercept_b0: float


# TODO (Step 2): We will implement and walk through:
# - sample_features(n, cfg, rng)
# - compute_true_logits(df, intercept_b0, ...)
# - solve_intercept_for_base_rate(df_probe, target_base_rate)
# - generate_reference_splits(cfg, rng)
# - generate_production_windows(cfg, intercept_b0, rng)

