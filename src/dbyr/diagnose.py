"""
Step 6 of Guided Build: Diagnosis Engine (diagnose.py).

Maps the 5-step check signals into a structured DiagnosticReport with:
- per-check status (pass / fail / unknown-if-no-labels)
- signal vector
- likely_cause
- recommended_response
- human-readable rationale
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any


@dataclass
class DiagnosticReport:
    """Structured output of diagnose()."""

    check_status: dict[str, str]
    signals: dict[str, float]
    likely_cause: str
    recommended_response: str
    rationale: str
    metadata: dict[str, Any] = field(default_factory=dict)


def diagnose(*args: Any, **kwargs: Any) -> DiagnosticReport:
    """Placeholder until Step 6."""
    raise NotImplementedError("diagnose() will be implemented in Step 6.")

