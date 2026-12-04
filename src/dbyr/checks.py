"""
Step 5 of Guided Build: The 5-Step Diagnostic Checks (checks.py).

Implements the ordered checks calibrated against Null-scenario noise bands:
1. Input validation (schema, nulls, range/scale spikes, unseen categories)
2. Population / base-rate check (predicted positive rate & observed base rate)
3. Calibration check (ECE, Brier, reliability shift)
4. Threshold review (cost at current threshold vs re-optimized threshold)
5. Ranking check (ROC-AUC vs reference noise band)
"""

from __future__ import annotations

# TODO (Step 5): We will implement NullNoiseBands and the 5 check functions.

