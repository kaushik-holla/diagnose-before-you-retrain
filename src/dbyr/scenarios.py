"""
Step 4 of Guided Build: Failure-Mode Injectors (scenarios.py).

Implements Modes 0-5 + Recalibration-Masking:
- Mode 0: Null / Control (sampling noise only)
- Mode 1: Upstream feature / pipeline break (x4 unit scale, x5 nulls->0, x6 remap)
- Mode 2: Base-rate (prior) shift holding P(x|y) fixed via class-conditional resampling
- Mode 3: Calibration drift holding ranking fixed via strictly monotone log-odds distortion
- Mode 4: Stale decision threshold (business cost ratio c_FP:c_FN changes)
- Mode 5: Concept drift (non-monotonic change in P(y|x): flip x2, activate x8)
"""

from __future__ import annotations

# TODO (Step 4): We will implement each failure mode injector and the headline sweep.

