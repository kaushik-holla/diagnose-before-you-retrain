"""
Step 9 of Guided Build: US Census ACS PUMS Loader & Replay (public/acs.py).

Uses folktables (ACSIncome), explicitly drops protected attributes SEX and RAC1P,
caches downloads locally under data/acs_cache/ (gitignored), and replays shifts
across years/states + a semi-synthetic pipeline break on WKHP.
"""

from __future__ import annotations

PROTECTED_ATTRIBUTES_TO_DROP = ("SEX", "RAC1P")

# TODO (Step 9): We will implement load_acs_income_state_year() and the replay pipeline.

