"""
SDSS Paper Expansion: UCI Bank Marketing Loader (public/bank.py).

Explicitly drops the label-leaking 'duration' feature.
"""

from __future__ import annotations

LEAKAGE_FEATURES_TO_DROP = ("duration",)

