"""
Unit and invariant tests for Diagnose Before You Retrain (dbyr).

We will add tests alongside each guided step:
- Step 1: AUC invariance under strictly monotone score transforms, ECE binning,
          and cost-optimal threshold vs brute-force search.
- Step 2-3: Deterministic SeedSequence reproducibility.
- Step 4: Prior-shift preserves P(x|y) class-conditional means.
- Step 5-6: Null scenario false-alarm rate & pipeline-break input check trigger.
- Step 9: ACS excludes SEX and RAC1P; Bank Marketing excludes duration.
"""

from __future__ import annotations

from dbyr.config import create_seed_streams, load_base_config


def test_seed_streams_are_deterministic_and_independent() -> None:
    """Verify master_seed spawns identical yet mutually independent child RNGs."""
    cfg = load_base_config()
    s1 = create_seed_streams(cfg["master_seed"])
    s2 = create_seed_streams(cfg["master_seed"])

    # Same stream across runs gives identical draws
    draw_1 = s1.reference_data.normal(size=5)
    draw_2 = s2.reference_data.normal(size=5)
    assert (draw_1 == draw_2).all()

    # Advancing one scenario stream never perturbs another scenario stream
    _ = s1.scenarios["null"].uniform(size=1000)
    assert (
        s1.scenarios["calibration_drift"].normal(size=5)
        == s2.scenarios["calibration_drift"].normal(size=5)
    ).all()

