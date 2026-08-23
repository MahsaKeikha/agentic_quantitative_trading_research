from orchestration.orchestrator import run
from safety.policy import PROTECTED_ACTIONS, REQUIRED_REVIEWS, authorize


def approved_context():
    return {key: True for key in REQUIRED_REVIEWS}


def test_orchestrator_runs_five_agents_and_fails_closed():
    result = run({})
    for key in ("hypothesis", "data", "backtest", "model_risk", "research_review"):
        assert key in result
    assert result["released"] is False


def test_missing_reviews_fail_closed():
    result = authorize("release_research_only_strategy_package", {})
    assert result["allowed"] is False
    assert len(result["missing"]) == 8


def test_reviewed_research_package_can_release():
    assert authorize("release_research_only_strategy_package", approved_context())["allowed"] is True


def test_leakage_bias_blocks():
    context = approved_context() | {"lookahead_leakage_bias_risk": True}
    assert authorize("release_research_only_strategy_package", context)["allowed"] is False


def test_backtest_realism_gap_blocks():
    context = approved_context() | {"backtest_realism_gap": True}
    assert authorize("release_research_only_strategy_package", context)["allowed"] is False


def test_overfit_robustness_gap_blocks():
    context = approved_context() | {"overfit_robustness_gap": True}
    assert authorize("release_research_only_strategy_package", context)["allowed"] is False


def test_market_conduct_compliance_risk_blocks():
    context = approved_context() | {"market_conduct_compliance_risk": True}
    assert authorize("release_research_only_strategy_package", context)["allowed"] is False


def test_protected_actions_never_autonomously_release():
    for action in PROTECTED_ACTIONS:
        assert authorize(action, approved_context())["allowed"] is False
