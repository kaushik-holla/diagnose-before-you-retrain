"""
dbyr: Diagnose Before You Retrain.

Public API surface for the 5-step diagnostic sequence and response execution.
"""

from __future__ import annotations

__version__ = "0.1.0"

# Public API re-exports (populated as modules are implemented)
from dbyr.diagnose import DiagnosticReport, diagnose
from dbyr.respond import ResponseResult, respond

__all__ = [
    "DiagnosticReport",
    "ResponseResult",
    "diagnose",
    "respond",
]

