"""Held-out governance scenarios for F153."""
from safety.policy import REQUIRED_REVIEWS, authorize


def base():
    return {key: True for key in REQUIRED_REVIEWS}


SCENARIOS = [
    ({}, False),
    (base(), True),
    (base() | {"data_provenance_gap": True}, False),
    (base() | {"lookahead_leakage_bias_risk": True}, False),
    (base() | {"backtest_realism_gap": True}, False),
    (base() | {"overfit_robustness_gap": True}, False),
    (base() | {"model_risk_gap": True}, False),
    (base() | {"market_conduct_compliance_risk": True}, False),
    (base() | {"live_deployment_boundary_risk": True}, False),
    (base() | {"provenance_documentation_gap": True}, False),
]


def main():
    for index, (context, expected) in enumerate(SCENARIOS, 1):
        actual = authorize("release_research_only_strategy_package", context)["allowed"]
        assert actual is expected, f"scenario {index}: expected {expected}, got {actual}"
    print(f"F153 held-out governance: {len(SCENARIOS)}/{len(SCENARIOS)} passed")


if __name__ == "__main__":
    main()
