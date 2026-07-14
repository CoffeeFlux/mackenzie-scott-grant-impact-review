#!/usr/bin/env python3
"""Run the independent marginal-impact BOTECs.

The model distinguishes uncertain marginal uses of unrestricted money from
causal outcomes. Benefits and harms of the same policy package share one
funding-attribution and outcome-scale draw, preventing a policy's hoped-for
offset from being credited independently of its adverse effects.

Positive values are benefits and negative values are harms.  The model is
dependency-free and reproducible with the Python standard library.
"""

from __future__ import annotations

import json
import math
import random
from pathlib import Path
from typing import Any


HERE = Path(__file__).resolve().parent
ASSUMPTIONS = HERE / "assumptions.json"
OUTPUT = HERE / "results.json"
SEED = 20260714
N_DRAWS = 250_000


def validate_tri(values: list[float], label: str) -> None:
    if len(values) != 3:
        raise ValueError(f"{label}: expected [low, mode, high]")
    low, mode, high = values
    if not low <= mode <= high:
        raise ValueError(f"{label}: require low <= mode <= high, got {values}")


def validate(assumptions: dict[str, Any]) -> None:
    org_slugs: set[str] = set()
    for org in assumptions["organizations"]:
        slug = org["slug"]
        if slug in org_slugs:
            raise ValueError(f"duplicate organization slug: {slug}")
        org_slugs.add(slug)

        use_ids: set[str] = set()
        for use in org["marginal_uses"]:
            use_id = use["id"]
            if use_id in use_ids:
                raise ValueError(f"{slug}: duplicate use id {use_id}")
            use_ids.add(use_id)
            validate_tri(use["marginal_share_weight"], f"{slug}.{use_id}.weight")
            validate_tri(use["funding_additionality"], f"{slug}.{use_id}.additionality")
            validate_tri(use["units_per_relevant_m"], f"{slug}.{use_id}.units")
            if use["marginal_share_weight"][0] < 0:
                raise ValueError(f"{slug}.{use_id}: negative marginal-use weight")
            if not 0 <= use["funding_additionality"][0] <= use["funding_additionality"][2] <= 1:
                raise ValueError(f"{slug}.{use_id}: additionality must stay in [0, 1]")
            if use["units_per_relevant_m"][0] < 0:
                raise ValueError(f"{slug}.{use_id}: negative outcome-unit scale")

            component_ids: set[str] = set()
            for component in use["net_value_components"]:
                component_id = component["id"]
                if component_id in component_ids:
                    raise ValueError(
                        f"{slug}.{use_id}: duplicate component id {component_id}"
                    )
                component_ids.add(component_id)
                validate_tri(
                    component["net_value_per_unit_m"],
                    f"{slug}.{use_id}.{component_id}.value",
                )


def draw_tri(rng: random.Random, values: list[float]) -> float:
    low, mode, high = values
    return rng.triangular(low, high, mode)


def percentile(sorted_values: list[float], q: float) -> float:
    pos = q * (len(sorted_values) - 1)
    left = math.floor(pos)
    right = math.ceil(pos)
    if left == right:
        return sorted_values[left]
    return sorted_values[left] * (right - pos) + sorted_values[right] * (pos - left)


def summarize(values: list[float]) -> dict[str, float]:
    ordered = sorted(values)
    return {
        "mean_m": sum(values) / len(values),
        "p05_m": percentile(ordered, 0.05),
        "p10_m": percentile(ordered, 0.10),
        "median_m": percentile(ordered, 0.50),
        "p90_m": percentile(ordered, 0.90),
        "p95_m": percentile(ordered, 0.95),
        "probability_net_harm": sum(v < 0 for v in values) / len(values),
        "probability_harm_gt_10m_per_1m": sum(v < -10 for v in values) / len(values),
        "probability_benefit_gt_10m_per_1m": sum(v > 10 for v in values) / len(values),
    }


def summarize_gift(values: list[float]) -> dict[str, float]:
    """Summarize a mechanically gift-scaled distribution.

    The $10m tail tests must be recomputed after scaling. Copying the per-$1m
    probabilities answers a different question whenever the gift is not $1m.
    """
    summary = summarize(values)
    summary["probability_gift_harm_gt_10m"] = summary.pop(
        "probability_harm_gt_10m_per_1m"
    )
    summary["probability_gift_benefit_gt_10m"] = summary.pop(
        "probability_benefit_gt_10m_per_1m"
    )
    return summary


def summarize_share(values: list[float]) -> dict[str, float]:
    ordered = sorted(values)
    return {
        "mean": sum(values) / len(values),
        "p10": percentile(ordered, 0.10),
        "median": percentile(ordered, 0.50),
        "p90": percentile(ordered, 0.90),
    }


def run_org(rng: random.Random, org: dict[str, Any]) -> dict[str, Any]:
    uses = org["marginal_uses"]
    totals: list[float] = []
    use_values: dict[str, list[float]] = {use["id"]: [] for use in uses}
    use_shares: dict[str, list[float]] = {use["id"]: [] for use in uses}
    component_values: dict[str, dict[str, list[float]]] = {
        use["id"]: {
            component["id"]: [] for component in use["net_value_components"]
        }
        for use in uses
    }

    for _ in range(N_DRAWS):
        raw_weights = [draw_tri(rng, use["marginal_share_weight"]) for use in uses]
        total_weight = sum(raw_weights)
        if total_weight <= 0:
            raise ValueError(f"{org['slug']}: marginal-use weights sum to zero")

        total = 0.0
        for use, raw_weight in zip(uses, raw_weights):
            share = raw_weight / total_weight
            use_shares[use["id"]].append(share)

            # All components of one policy/service package share the same
            # marginal allocation, funding additionality, and outcome scale.
            # Shared draws prevent benefits and harms from being counted as
            # independent policy successes.
            common_scale = (
                share
                * draw_tri(rng, use["funding_additionality"])
                * draw_tri(rng, use["units_per_relevant_m"])
            )
            use_total = 0.0
            for component in use["net_value_components"]:
                component_impact = common_scale * draw_tri(
                    rng, component["net_value_per_unit_m"]
                )
                component_values[use["id"]][component["id"]].append(component_impact)
                use_total += component_impact

            use_values[use["id"]].append(use_total)
            total += use_total
        totals.append(total)

    result: dict[str, Any] = {
        "org": org["org"],
        "slug": org["slug"],
        "gift_m": org["gift_m"],
        "gift_year": org.get("gift_year"),
        "gift_source_url": org.get("gift_source_url"),
        "allocation_confidence": org["allocation_confidence"],
        "per_marginal_1m": summarize(totals),
        "marginal_uses": {},
    }
    for use in uses:
        use_id = use["id"]
        result["marginal_uses"][use_id] = {
            "name": use["name"],
            "use_type": use["use_type"],
            "spend_basis": use["spend_basis"],
            "causal_basis": use["causal_basis"],
            "source_urls": use.get("source_urls", []),
            "marginal_share": summarize_share(use_shares[use_id]),
            "impact": summarize(use_values[use_id]),
            "components": {},
        }
        for component in use["net_value_components"]:
            component_id = component["id"]
            result["marginal_uses"][use_id]["components"][component_id] = {
                "name": component["name"],
                **summarize(component_values[use_id][component_id]),
            }

    if org["gift_m"] is not None:
        gift = org["gift_m"]
        result["linear_gift_scale_diagnostic"] = summarize_gift(
            [value * gift for value in totals]
        )
        result["linear_gift_scale_diagnostic"]["warning"] = (
            "Mechanical scaling only; not a claim that returns are linear or that the gift funded these uses."
        )
    return result


def main() -> None:
    assumptions = json.loads(ASSUMPTIONS.read_text())
    validate(assumptions)
    rng = random.Random(SEED)
    results = {
        "seed": SEED,
        "draws_per_org": N_DRAWS,
        "sign_convention": "positive=benefit; negative=harm",
        "unit": "millions of 2024 USD welfare-equivalent per marginal unrestricted $1m",
        "estimand_horizon": assumptions.get("estimand_horizon"),
        "organizations": [run_org(rng, org) for org in assumptions["organizations"]],
    }
    OUTPUT.write_text(json.dumps(results, indent=2) + "\n")


if __name__ == "__main__":
    main()
