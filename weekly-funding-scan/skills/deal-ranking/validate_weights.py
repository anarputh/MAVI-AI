#!/usr/bin/env python3
"""
Quick sanity-check for weights_config.json — run after editing to make sure
nothing broke. Not required, just a safety net.

Usage:
    python3 validate_weights.py weights_config.json
"""
import json
import sys


def validate(config: dict) -> list[str]:
    errors = []

    required_top = [
        "component_weights", "stage_age_benchmarks", "investor_tier_scores",
        "entry_return_attractiveness", "sector_mandate_fit",
        "ai_software_priority", "strategic_technology_fit",
        "multipliers", "hard_exclusion", "final_rank_mapping",
    ]
    for key in required_top:
        if key not in config:
            errors.append(f"Missing required section: '{key}'")
    if errors:
        return errors

    cw = config["component_weights"]
    baseline = cw.get("series_b_plus_baseline_weights", {})
    total = sum(baseline.values())
    if abs(total - 100.0) > 0.01:
        errors.append(f"series_b_plus_baseline_weights sums to {total}, should sum to 100")

    if any(v < 0 for v in baseline.values()):
        errors.append("series_b_plus_baseline_weights contains a negative value")

    stage_cq = cw.get("stage_conditional_commercial_quality_weight", {})
    if stage_cq.get("series_b_plus") != baseline.get("commercial_quality"):
        errors.append(
            "stage_conditional_commercial_quality_weight.series_b_plus doesn't match "
            "series_b_plus_baseline_weights.commercial_quality — keep these two in sync"
        )

    fixed_total = sum(baseline[k] for k in cw.get("fixed_across_all_stages", []) if k in baseline)
    redistrib = {k: v for k, v in cw.get("redistribution_ratio", {}).items() if not k.startswith("_")}
    ratio_sum = sum(redistrib.values())

    for stage_key, cq_weight in stage_cq.items():
        if stage_key.startswith("_"):
            continue
        freed = baseline.get("commercial_quality", 27.0) - cq_weight
        derived_total = fixed_total + cq_weight
        for comp, ratio in redistrib.items():
            derived_total += baseline.get(comp, 0) + (freed * ratio / ratio_sum if ratio_sum else 0)
        if abs(derived_total - 100.0) > 0.05:
            errors.append(f"Stage '{stage_key}' works out to {derived_total:.2f}%, should be 100%")

    tiers = config["investor_tier_scores"]
    for key in ["tier_1", "tier_2", "tier_3_named_examples", "unlisted_undisclosed"]:
        if key not in tiers:
            errors.append(f"investor_tier_scores is missing '{key}'")
    if all(k in tiers for k in ["tier_1", "tier_2", "tier_3_named_examples", "unlisted_undisclosed"]):
        scores = [tiers["tier_1"]["score"], tiers["tier_2"]["score"],
                  tiers["tier_3_named_examples"]["score"], tiers["unlisted_undisclosed"]["score"]]
        if scores != sorted(scores, reverse=True):
            errors.append("investor tier scores should generally be descending tier_1 > tier_2 > tier_3 > unlisted")
        for key in ["tier_1", "tier_2", "tier_3_named_examples"]:
            if not tiers[key].get("investors"):
                errors.append(f"investor_tier_scores.{key} has no investors listed")

    bands = sorted(config["final_rank_mapping"]["bands"], key=lambda b: b["percentile_min"])
    if bands[0]["percentile_min"] != 0 or bands[-1]["percentile_max"] != 100:
        errors.append("final_rank_mapping bands don't fully cover 0-100")
    for a, b in zip(bands, bands[1:]):
        if a["percentile_max"] != b["percentile_min"]:
            errors.append(f"Gap/overlap between band {a['band']} and band {b['band']}")

    return errors


def main():
    if len(sys.argv) != 2:
        print("Usage: python3 validate_weights.py weights_config.json")
        sys.exit(1)
    with open(sys.argv[1]) as f:
        config = json.load(f)
    errors = validate(config)
    if errors:
        print(f"❌ Found {len(errors)} issue(s):\n")
        for e in errors:
            print(f"  - {e}")
        sys.exit(1)
    print("✅ Looks good — weights are internally consistent.")


if __name__ == "__main__":
    main()
