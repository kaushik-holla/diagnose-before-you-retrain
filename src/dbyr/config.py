"""
Configuration loading and deterministic SeedSequence plumbing.

Ensures every component (data generation, model fitting, bootstrap CIs, and
each failure-mode scenario) draws from an independent child RNG stream spawned
from a single master_seed.
"""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Any

import numpy as np
import yaml

REPO_ROOT = Path(__file__).resolve().parents[2]
CONFIGS_DIR = REPO_ROOT / "configs"
RESULTS_DIR = REPO_ROOT / "results"
FIGURES_DIR = RESULTS_DIR / "figures"


@dataclass(frozen=True)
class SeedStreams:
    """Independent numpy Generator streams spawned from a single master seed."""

    master_seed: int
    reference_data: np.random.Generator
    production_data: np.random.Generator
    model_fit: np.random.Generator
    bootstrap: np.random.Generator
    scenarios: dict[str, np.random.Generator]


def load_base_config(path: Path | None = None) -> dict[str, Any]:
    """Load configs/base.yaml."""
    cfg_path = path or (CONFIGS_DIR / "base.yaml")
    with open(cfg_path, "r", encoding="utf-8") as f:
        return yaml.safe_load(f)


def load_scenario_config(scenario_name: str) -> dict[str, Any]:
    """Load base config merged with a specific scenario YAML override."""
    base = load_base_config()
    scen_path = CONFIGS_DIR / "scenarios" / f"{scenario_name}.yaml"
    with open(scen_path, "r", encoding="utf-8") as f:
        override = yaml.safe_load(f)
    merged = {**base, **override}
    return merged


def create_seed_streams(master_seed: int | None = None) -> SeedStreams:
    """
    Spawn deterministic, statistically independent RNG streams from master_seed.

    Changing one scenario or bootstrap parameter will never reshuffle the
    reference data or other scenarios.
    """
    if master_seed is None:
        master_seed = int(load_base_config()["master_seed"])

    scenario_names = [
        "null",
        "pipeline_break",
        "base_rate_shift",
        "calibration_drift",
        "stale_threshold",
        "concept_drift",
        "headline_sweep",
        "recal_masking",
        "acs_replay",
    ]
    ss = np.random.SeedSequence(master_seed)
    children = ss.spawn(4 + len(scenario_names))

    scen_streams = {
        name: np.random.default_rng(children[4 + idx])
        for idx, name in enumerate(scenario_names)
    }

    return SeedStreams(
        master_seed=master_seed,
        reference_data=np.random.default_rng(children[0]),
        production_data=np.random.default_rng(children[1]),
        model_fit=np.random.default_rng(children[2]),
        bootstrap=np.random.default_rng(children[3]),
        scenarios=scen_streams,
    )

