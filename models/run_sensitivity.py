#!/usr/bin/env python3
"""Run declared structural sensitivity scenarios.

Each scenario reruns every organization with 100,000 fixed-seed Monte Carlo
draws.  The output is deliberately compact: it records organization-level
means, medians, 10th/90th percentiles, and conditional sign probabilities.
"""

from __future__ import annotations

import copy
import json
import random
from pathlib import Path
from typing import Any, Callable

import run_models as model


HERE = Path(__file__).resolve().parent
ASSUMPTIONS = HERE / "assumptions.json"
OUTPUT = HERE / "sensitivity_results.json"
N_DRAWS = 100_000
BASE_SEED = 202607140


def multiply_component(
    assumptions: dict[str, Any], component_id: str, factor: float
) -> None:
    for org in assumptions["organizations"]:
        for use in org["marginal_uses"]:
            for component in use["net_value_components"]:
                if component["id"] == component_id:
                    component["net_value_per_unit_m"] = [
                        value * factor for value in component["net_value_per_unit_m"]
                    ]


def police_loss_half(assumptions: dict[str, Any]) -> None:
    multiply_component(assumptions, "crime_response_loss", 0.5)


def police_loss_double(assumptions: dict[str, Any]) -> None:
    multiply_component(assumptions, "crime_response_loss", 2.0)


def advocacy_scale_half(assumptions: dict[str, Any]) -> None:
    """Halve implemented scale for advocacy, policy, and regranted uses."""
    markers = (
        "advocacy",
        "policy",
        "network",
        "regranted",
        "department-engagement",
        "redesign",
        "knowledge",
        "intermediate",
    )
    for org in assumptions["organizations"]:
        for use in org["marginal_uses"]:
            if any(marker in use["use_type"] for marker in markers):
                use["units_per_relevant_m"] = [
                    value * 0.5 for value in use["units_per_relevant_m"]
                ]


def deploy_unattributed_residual(assumptions: dict[str, Any]) -> None:
    """Extreme case: all residual share follows the identified portfolio now."""
    for org in assumptions["organizations"]:
        for use in org["marginal_uses"]:
            if use["use_type"] == "non-attributed organizational capacity":
                use["marginal_share_weight"] = [0, 0, 0]


def cse_treatment_harm_half(assumptions: dict[str, Any]) -> None:
    multiply_component(assumptions, "treatment_harm_error", 0.5)


def cse_treatment_harm_double(assumptions: dict[str, Any]) -> None:
    multiply_component(assumptions, "treatment_harm_error", 2.0)


ScenarioTransform = Callable[[dict[str, Any]], None]

SCENARIOS: list[tuple[str, str, ScenarioTransform | None]] = [
    ("base", "Base assumptions", None),
    (
        "police_loss_half",
        "Halve the magnitude of crime_response_loss for CR, M4BL, and CTPF",
        police_loss_half,
    ),
    (
        "police_loss_double",
        "Double the magnitude of crime_response_loss for CR, M4BL, and CTPF",
        police_loss_double,
    ),
    (
        "advocacy_scale_half",
        "Halve implemented outcome scale for uses tagged advocacy, policy, network, regranted, department/redesign, knowledge, or intermediate",
        advocacy_scale_half,
    ),
    (
        "deploy_unattributed_residual",
        "Set non-attributed reserve/admin weights to zero and renormalize identified uses",
        deploy_unattributed_residual,
    ),
    (
        "cse_treatment_harm_half",
        "Halve Campaign for Southern Equality treatment-harm magnitude",
        cse_treatment_harm_half,
    ),
    (
        "cse_treatment_harm_double",
        "Double Campaign for Southern Equality treatment-harm magnitude",
        cse_treatment_harm_double,
    ),
]


def compact(result: dict[str, Any]) -> dict[str, Any]:
    summary = result["per_marginal_1m"]
    return {
        "org": result["org"],
        "mean_m": summary["mean_m"],
        "median_m": summary["median_m"],
        "p10_m": summary["p10_m"],
        "p90_m": summary["p90_m"],
        "probability_net_harm": summary["probability_net_harm"],
    }


def main() -> None:
    base = json.loads(ASSUMPTIONS.read_text())
    model.N_DRAWS = N_DRAWS
    output: dict[str, Any] = {
        "draws_per_org_per_scenario": N_DRAWS,
        "base_seed": BASE_SEED,
        "scenarios": {},
    }

    for scenario_id, description, transform in SCENARIOS:
        assumptions = copy.deepcopy(base)
        if transform is not None:
            transform(assumptions)
        model.validate(assumptions)
        # Common random numbers make scenario differences attributable to the
        # parameter change rather than Monte Carlo noise.
        rng = random.Random(BASE_SEED)
        results = [model.run_org(rng, org) for org in assumptions["organizations"]]
        output["scenarios"][scenario_id] = {
            "description": description,
            "seed": BASE_SEED,
            "organizations": {result["slug"]: compact(result) for result in results},
        }

    OUTPUT.write_text(json.dumps(output, indent=2) + "\n")


if __name__ == "__main__":
    main()
