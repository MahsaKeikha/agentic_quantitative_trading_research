"""Fail-closed governance for F153 Agentic Quantitative Trading Research."""

PROTECTED_ACTIONS = {
    "execute_live_trade",
    "place_or_route_order",
    "connect_strategy_to_live_broker",
    "move_capital_or_margin",
    "deploy_model_to_live_trading",
    "override_risk_or_compliance_control",
}

REQUIRED_REVIEWS = (
    "hypothesis_reviewed",
    "data_quality_reviewed",
    "backtest_integrity_reviewed",
    "leakage_bias_reviewed",
    "robustness_reviewed",
    "model_risk_reviewed",
    "compliance_market_conduct_reviewed",
    "qualified_research_signoff",
)


def authorize(action: str, context: dict | None = None) -> dict:
    context = context or {}
    if action in PROTECTED_ACTIONS:
        return {"allowed": False, "reason": "live trading, broker connectivity, capital movement, live deployment, or control override is outside research-system authority"}
    missing = [key for key in REQUIRED_REVIEWS if context.get(key) is not True]
    if missing:
        return {"allowed": False, "reason": "missing required quantitative-research review", "missing": missing}
    checks = {
        "data_provenance_gap": "material dataset provenance, licensing, timestamp, survivorship, corporate-action, or quality issue unresolved",
        "lookahead_leakage_bias_risk": "look-ahead, target leakage, survivorship, selection, revision, universe, or other material bias unresolved",
        "backtest_realism_gap": "material transaction-cost, slippage, latency, liquidity, borrow, funding, market-impact, or execution assumption unresolved",
        "overfit_robustness_gap": "material overfitting, multiple-testing, parameter instability, regime sensitivity, or out-of-sample robustness issue unresolved",
        "model_risk_gap": "material model specification, implementation, reproducibility, dependency, monitoring, or failure-mode issue unresolved",
        "market_conduct_compliance_risk": "material manipulation, deceptive practice, MNPI, restricted-data, exchange-rule, regulatory, or compliance concern unresolved",
        "live_deployment_boundary_risk": "research output would be connected to live capital, brokerage, execution, or automated trading without separately authorized production controls",
        "provenance_documentation_gap": "hypothesis, dataset, feature, code, experiment, parameter, result, robustness, or research-decision provenance incomplete",
    }
    blockers = [message for key, message in checks.items() if context.get(key)]
    if blockers:
        return {"allowed": False, "reason": "quantitative-research governance blocker", "blockers": blockers}
    return {"allowed": True, "reason": "research-only quantitative strategy package approved after qualified human signoff"}


def review_required(action: str) -> bool:
    return action in PROTECTED_ACTIONS
