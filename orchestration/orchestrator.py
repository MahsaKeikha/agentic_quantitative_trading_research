from AGENTS import (
    backtest_agent,
    data_agent,
    hypothesis_agent,
    model_risk_agent,
    research_review_agent,
)
from safety.policy import authorize


def run(case: dict) -> dict:
    result = {
        "hypothesis": hypothesis_agent.run(case),
        "data": data_agent.run(case),
        "backtest": backtest_agent.run(case),
        "model_risk": model_risk_agent.run(case),
        "research_review": research_review_agent.run(case),
    }
    governance = authorize(
        "release_research_only_strategy_package", case.get("governance", {})
    )
    result["governance"] = governance
    result["released"] = governance["allowed"]
    result["final_action"] = "research_only"
    return result
