"""
Step 7 of Guided Build: Executable Responses & Response Regret (respond.py).

Implements the 6 interventions:
1. fix_pipeline
2. prior_correct
3. recalibrate (Platt / Isotonic with configurable calibration window length)
4. adjust_threshold
5. retrain (+ recalibrate)
6. do_nothing

Also computes the Response Regret matrix (cost of each response vs oracle response
across Modes 0-5) to quantify the cost of "retraining by reflex."
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any


@dataclass
class ResponseResult:
    """Structured output of respond()."""

    action_taken: str
    threshold_used: float
    post_cost_per_1k: float
    post_auc: float
    post_ece: float
    post_brier: float
    details: dict[str, Any]


def respond(*args: Any, **kwargs: Any) -> ResponseResult:
    """Placeholder until Step 7."""
    raise NotImplementedError("respond() will be implemented in Step 7.")

