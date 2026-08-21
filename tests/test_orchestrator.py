from orchestration.orchestrator import run
def test_research_only(): assert run({})['final_action']=='research_only'
