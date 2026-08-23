# F153 | Agentic Quantitative Trading Research | L3 Gold Standard | v1.0

A governed five-agent reference architecture for research-only quantitative strategy development across hypothesis formation, dataset validation, backtesting, leakage and bias controls, robustness testing, model-risk review, compliance, provenance, and qualified human research signoff.

F153 is strictly a quantitative research system. It is not a live trading engine, broker, order-management system, execution-management system, portfolio manager, market-making system, custodian, or autonomous investment authority. It cannot execute live trades, place or route orders, connect strategies to live brokers, move capital or margin, deploy models to live trading, or override risk or compliance controls.

## Quantitative-research lifecycle

```text
Research Question
        -> Falsifiable Hypothesis
        -> Dataset and Point-in-Time Validation
        -> Backtest Design and Execution
        -> Leakage, Bias, Cost, and Robustness Review
        -> Model-Risk and Market-Conduct Review
        -> Qualified Research Signoff
        -> Research-Only Package
```

The workflow fails closed when required reviews are missing or when material data-provenance, leakage, bias, backtest-realism, overfitting, robustness, model-risk, market-conduct, live-deployment, or provenance issues remain unresolved.

## Five-agent architecture

| Agent | Responsibility | Core question |
|---|---|---|
| Hypothesis Agent | Structures economic rationale, signal definition, universe, horizon, expected mechanism, falsification criteria, preregistered tests, and alternative explanations | What exactly is the hypothesis and what evidence would disconfirm it? |
| Data Agent | Reviews dataset provenance, timestamps, licensing, revisions, corporate actions, missingness, universe construction, survivorship, joins, labels, and point-in-time integrity | Could the data make the result look better than information actually available at the time? |
| Backtest Agent | Structures portfolio formation, signal timing, execution lag, transaction costs, slippage, borrow, funding, liquidity, market impact, benchmark, and performance measurement | Does the simulation approximate a feasible historical research experiment? |
| Model Risk Agent | Reviews overfitting, multiple testing, instability, sensitivity, regime dependence, implementation risk, reproducibility, failure modes, and monitoring requirements | How could the model be wrong even if the backtest looks strong? |
| Research Review Agent | Synthesizes hypothesis, data, backtest, robustness, limitations, compliance, disconfirming evidence, open questions, and research-only signoff | Is the work sufficiently credible for research use without implying live-trading authorization? |

Agents support quantitative researchers, model validators, research engineers, data scientists, risk teams, investment research teams, academic researchers, and authorized human reviewers. They do not replace traders, portfolio managers, compliance officers, model-risk committees, brokers, exchanges, fiduciaries, or production trading controls.

## Repository structure

```text
AGENTS/
├── hypothesis_agent.py
├── data_agent.py
├── backtest_agent.py
├── model_risk_agent.py
└── research_review_agent.py

SKILLS/
├── hypothesis_reasoning.py
├── data_quality.py
├── backtest_reasoning.py
├── model_risk.py
└── review_reasoning.py

TOOLS/
├── dataset_registry.py
├── leakage_check.py
├── backtest_report.py
├── robustness_matrix.py
└── execution_gate.py

orchestration/
memory/
observability/
evals/
benchmarks/
examples/
docs/
prompts/
config/
safety/
tests/
.github/workflows/ci.yml
run.py
pyproject.toml
README.md
```

## Research-only boundary

The architecture deliberately separates research approval from production deployment. A strategy can pass every F153 research gate and still have no authority to trade.

Production trading requires a separately governed system with broker authorization, capital allocation, portfolio mandate, pre-trade risk, compliance, execution controls, kill switches, operational monitoring, reconciliation, incident response, and accountable human authority.

## Hypothesis architecture

The executable policy requires `hypothesis_reviewed`.

A quantitative hypothesis should identify the universe, signal, economic or behavioral mechanism, formation period, holding period, rebalance logic, target variable, expected direction, benchmark, evaluation metric, and falsification criteria.

## Falsifiability

A research claim should be capable of failing. Hypotheses such as "the model finds alpha" are insufficient without a defined universe, timing, metric, benchmark, and test.

## Economic rationale

Statistical association is not automatically an economic mechanism. Research should distinguish economic intuition, behavioral explanation, institutional mechanism, risk premium, market microstructure effect, accounting relation, and purely empirical pattern.

## Preregistration

Where practical, researchers can preregister the primary hypothesis, sample, transformations, parameters, metrics, and robustness tests before examining final results. This helps distinguish confirmatory analysis from exploratory discovery.

## Exploratory research

Exploratory analysis is legitimate when labeled honestly. Results discovered through repeated searching should not be presented as if they came from a single prespecified test.

## Data architecture

The executable policy requires `data_quality_reviewed`. `data_provenance_gap` blocks release when material dataset provenance, licensing, timestamp, survivorship, corporate-action, or quality issues remain unresolved.

`TOOLS/dataset_registry.py` can preserve dataset name, vendor, version, coverage, frequency, timestamp convention, publication lag, revision policy, license, universe, corporate-action handling, missingness, transformations, and owner.

## Point-in-time integrity

Backtests should use information that would actually have been available at each simulated decision time. Current databases can contain corrected, restated, backfilled, or survivorship-filtered information that was unavailable historically.

## Timestamps

Every material field should have a clear timestamp meaning. Event time, publication time, exchange time, vendor-receipt time, ingestion time, effective time, and revision time can differ.

## Time zones

Market research should preserve exchange calendars, daylight-saving changes, local time zones, UTC conversion, session boundaries, holidays, half days, overnight sessions, and timestamp precision.

## Publication lag

Fundamental, macroeconomic, analyst, regulatory, and alternative datasets can have reporting lags. Using period-end values before their actual publication creates look-ahead bias.

## Revisions

Macroeconomic releases, fundamentals, estimates, classifications, and vendor histories can be revised. Research should distinguish first-release values from latest-vintage values when timing matters.

## Survivorship bias

A current constituent list excludes delisted, acquired, bankrupt, merged, or otherwise removed securities. Historical universes should be reconstructed point in time where required.

## Delistings

Delisting returns and terminal outcomes can materially affect strategy results. Silently dropping failed securities can create severe upward bias.

## Corporate actions

Splits, reverse splits, dividends, rights, spinoffs, mergers, symbol changes, tender offers, distributions, and other actions should be handled consistently with the research objective.

## Universe construction

Eligibility rules should be explicit and applied using contemporaneously available information. Current market capitalization, liquidity, index membership, sector classification, or exchange status should not be projected backward without justification.

## Selection bias

Selecting markets, securities, periods, factors, or parameters after seeing outcomes can overstate evidence.

## Missing data

Forward filling, interpolation, deletion, zero filling, and imputation can each create different biases. Missingness should be characterized before transformation.

## Outliers

Winsorization, clipping, trimming, robust scaling, and exclusion rules should be documented and applied consistently. Removing inconvenient observations after seeing performance is a research risk.

## Data snooping

Repeatedly testing many datasets, features, markets, windows, and transformations increases the probability of finding spurious significance.

## Leakage and bias architecture

The executable policy requires `leakage_bias_reviewed`. `lookahead_leakage_bias_risk` blocks release when look-ahead, target leakage, survivorship, selection, revision, universe, or other material bias remains unresolved.

`TOOLS/leakage_check.py` can inspect feature timing, label construction, train-test boundaries, publication lags, universe formation, joins, future information, and preprocessing scope.

## Target leakage

Features must not contain information derived directly or indirectly from the future target. Leakage can occur through normalization, imputation, feature engineering, labels, joins, aggregates, or revised datasets.

## Preprocessing leakage

Scaling, feature selection, dimensionality reduction, imputation, encoding, and hyperparameter tuning should be fit within the training sample rather than across the complete dataset when that would expose future information.

## Cross-sectional leakage

At each timestamp, cross-sectional transformations should use only information available across the eligible universe at that time.

## Label overlap

Overlapping forward returns can create dependent observations and misleading statistical confidence. Validation should account for the structure of the target horizon.

## Backtest architecture

The executable policy requires `backtest_integrity_reviewed`. `backtest_realism_gap` blocks release when material transaction-cost, slippage, latency, liquidity, borrow, funding, market-impact, or execution assumptions remain unresolved.

`TOOLS/backtest_report.py` can preserve universe, signal timing, portfolio construction, rebalance frequency, execution assumptions, costs, benchmark, metrics, sample splits, and scenario results.

## Signal timing

The research engine should distinguish observation time, signal-computation time, decision time, order-submission assumption, execution time, and holding-period start.

## Execution lag

Assuming execution at the same price used to generate a signal can create unrealistic results. Appropriate lags depend on data frequency, market structure, and strategy design.

## Transaction costs

Backtests can include commissions, fees, bid-ask spread, slippage, taxes where relevant, borrow fees, financing, exchange fees, clearing costs, and market impact.

Zero-cost assumptions should be explicit and generally treated as diagnostic rather than deployable economics.

## Slippage

Slippage can depend on volatility, spread, liquidity, order size, participation, urgency, venue, time of day, and market regime.

## Market impact

A strategy that works at tiny notional size may fail at realistic capital. Capacity analysis should consider participation rates, turnover, liquidity, crowding, and nonlinear impact.

## Liquidity

Volume is not identical to executable liquidity. Research can consider quoted depth, spread, turnover, market hours, auction behavior, volatility, and stress conditions.

## Short selling

Short strategies require realistic availability, borrow fees, recalls, hard-to-borrow conditions, locate requirements, buy-ins, dividends, and asymmetric loss risk.

## Financing

Leveraged strategies should include realistic financing assumptions, margin, collateral, haircuts, and rate variation where material.

## Futures

Futures research should address contract rolls, expiry, multiplier, margin, settlement, continuous-series construction, term structure, and roll yield.

## Options

Options research should address contract specifications, implied volatility, strike and expiry selection, bid-ask spreads, exercise style, assignment, dividends, volatility surface, and sparse historical quotes.

## FX

Foreign-exchange research should preserve quote conventions, time zones, fixing times, carry, funding, holidays, and venue structure.

## Crypto and continuously traded markets

Continuously traded markets require explicit exchange, venue, funding, custody, market-fragmentation, outage, stablecoin, and data-quality assumptions. F153 remains research only.

## Benchmarking

Performance should be evaluated against an appropriate benchmark or null model. A positive raw return is not sufficient evidence of skill.

## Return measurement

Simple, logarithmic, gross, net, excess, hedged, and risk-adjusted returns answer different questions. Definitions should remain consistent.

## Compounding

Arithmetic averages do not equal compounded wealth growth. Strategy evaluation should distinguish average periodic return from geometric return.

## Risk-adjusted metrics

Sharpe, Sortino, information ratio, Calmar, alpha, beta, tracking error, and related measures depend on assumptions and can be unstable. No single metric should dominate research judgment.

## Drawdowns

Maximum drawdown, duration, recovery time, tail loss, and path dependence can reveal risks hidden by average-return metrics.

## Turnover

High turnover can destroy apparent gross alpha after costs and can signal unstable portfolio construction.

## Capacity

Capacity depends on capital, liquidity, turnover, participation, spread, volatility, market impact, short availability, and crowding. It is not a fixed property of a signal.

## Statistical inference

Financial observations are often non-normal, autocorrelated, heteroskedastic, cross-sectionally dependent, regime dependent, and subject to selection. Standard statistical assumptions should not be applied mechanically.

## Multiple testing

Testing hundreds or thousands of variants can produce apparently significant results by chance. Research should record the search process and use appropriate controls or skepticism.

## P-hacking

Repeatedly adjusting sample windows, exclusions, parameters, transformations, or metrics until significance appears is a model-risk concern.

## Backtest overfitting

A strategy can fit historical noise even when train and test sets are separated, especially when the overall research process repeatedly observes the holdout.

## Robustness architecture

The executable policy requires `robustness_reviewed`. `overfit_robustness_gap` blocks release when material overfitting, multiple-testing, parameter instability, regime sensitivity, or out-of-sample robustness issues remain unresolved.

`TOOLS/robustness_matrix.py` can preserve test, rationale, baseline, perturbation, result, interpretation, pass criteria, and reviewer.

## Train, validation, and test

Data splits should respect time ordering when the application is temporal. Random shuffling can leak regime and serial information.

## Walk-forward analysis

Walk-forward evaluation can repeatedly train on past data and test on subsequent unseen windows, approximating sequential research conditions.

## Purging and embargo

When labels overlap, purging and embargo techniques can reduce information contamination across folds.

## Out-of-sample testing

Out-of-sample performance should be genuinely unseen within the research process. Repeatedly consulting the same holdout turns it into training data in practice.

## Parameter sensitivity

A robust strategy should not generally depend on a single magical parameter value unless a strong structural reason exists.

## Perturbation tests

Useful tests can vary rebalance dates, signal lags, universe thresholds, cost assumptions, lookback windows, holding periods, winsorization, feature definitions, and portfolio constraints.

## Subperiods

Results should be examined across different market environments rather than relying only on aggregate full-sample performance.

## Regimes

Bull, bear, crisis, high-volatility, low-volatility, inflationary, deflationary, rising-rate, falling-rate, liquid, and illiquid regimes can reveal conditional behavior.

## Cross-market validation

When economically justified, a hypothesis can be tested across markets, countries, asset classes, sectors, or instruments. Failure to generalize can be informative rather than something to hide.

## Placebo tests

Placebos, shuffled labels, randomized timing, irrelevant features, and synthetic nulls can help identify accidental structure or pipeline leakage.

## Negative controls

A negative control should not produce the claimed effect. Unexpected success can indicate leakage, bias, or misspecification.

## Model-risk architecture

The executable policy requires `model_risk_reviewed`. `model_risk_gap` blocks release when material model specification, implementation, reproducibility, dependency, monitoring, or failure-mode issues remain unresolved.

## Model specification

Research should document objective, inputs, outputs, assumptions, transformations, parameters, training method, dependencies, constraints, and intended use.

## Baselines

Complex models should be compared with simple baselines. Complexity is not evidence of incremental predictive value.

## Machine learning

ML research should document feature timing, training windows, hyperparameter search, preprocessing, target definition, class balance, validation, calibration, interpretability, and drift risks.

## Deep learning

High-capacity models can amplify overfitting and reproducibility challenges. Architecture search, random seeds, training instability, hardware nondeterminism, and large search spaces should be considered.

## Feature importance

Feature importance does not necessarily imply causality. Different importance methods can produce different interpretations.

## Nonstationarity

Financial relationships can decay as participants adapt, regulation changes, technology evolves, market structure changes, or macro regimes shift.

## Structural breaks

Mergers, crises, exchange changes, decimalization, new regulations, new instruments, data-vendor methodology changes, and market evolution can create structural breaks.

## Crowding

A historically profitable strategy can deteriorate as more capital follows similar signals. Crowding can also increase crash risk.

## Reproducibility

Research should preserve code version, environment, package versions, random seeds where applicable, dataset version, configuration, parameters, and experiment identifier.

## Implementation verification

Independent implementation or targeted code review can detect sign errors, timestamp mistakes, indexing errors, unit errors, and silent assumptions.

## Numerical stability

Optimization, matrix inversion, covariance estimation, gradients, floating-point precision, and ill-conditioned systems can create unstable outputs.

## Optimization risk

Portfolio optimizers can turn small estimation errors into extreme weights. Constraints, shrinkage, regularization, and sensitivity analysis can be more important than solver sophistication.

## Market-conduct and compliance architecture

The executable policy requires `compliance_market_conduct_reviewed`. `market_conduct_compliance_risk` blocks release when material manipulation, deceptive practice, MNPI, restricted-data, exchange-rule, regulatory, or compliance concerns remain unresolved.

## Market manipulation boundary

F153 must not design or optimize strategies for spoofing, layering, wash trading, marking the close, pump-and-dump activity, deceptive order placement, artificial volume, false signals, coordinated manipulation, or evasion of market controls.

## MNPI

The research process should not solicit, ingest, exploit, or facilitate trading on material nonpublic information. Potential MNPI requires authorized compliance handling.

## Restricted data

Datasets can be restricted by confidentiality, privacy, contract, exchange terms, vendor license, employment duty, fiduciary duty, or law. Technical accessibility does not establish permission to use them.

## Alternative data

Alternative data should be reviewed for provenance, licensing, privacy, representativeness, MNPI risk, collection method, survivorship, timestamp integrity, and historical availability.

## Personal data

Research should minimize personal data and avoid unlawful or inappropriate profiling. Sensitive personal information should not become a trading signal merely because it can be obtained.

## Web data

Scraped data can change historically, disappear, be backfilled, or violate usage restrictions. Research should preserve lawful provenance and point-in-time availability.

## News and text data

Text strategies should preserve publication timestamps, updates, corrections, syndication, duplicate stories, source hierarchy, language, and model-version effects.

## Social data

Social-media activity can be manipulated by bots, coordinated campaigns, deleted posts, platform changes, selection effects, and API changes. Engagement is not ground truth.

## Sentiment

Sentiment models can drift with language, context, domain, sarcasm, entity resolution, and model updates. Historical inference should preserve the model version used.

## Research review

The executable policy requires `qualified_research_signoff`. Research signoff should verify that conclusions match evidence, limitations remain visible, robustness failures are disclosed, and the package remains research only.

## Research decision states

Useful states include `exploratory`, `under_review`, `failed_data_review`, `failed_backtest_review`, `failed_robustness`, `failed_model_risk`, `failed_compliance`, `research_approved`, and `archived`.

`research_approved` does not mean `approved_for_live_trading`.

## Live-deployment boundary

`live_deployment_boundary_risk` blocks release when research output would be connected to live capital, brokerage, execution, or automated trading without separately authorized production controls.

## Execution gate

`TOOLS/execution_gate.py` should preserve the architectural boundary between research artifacts and live execution. F153's policy independently protects live-trading actions even if another component attempts to request them.

## Protected actions

The safety policy permanently protects:

```text
execute_live_trade
place_or_route_order
connect_strategy_to_live_broker
move_capital_or_margin
deploy_model_to_live_trading
override_risk_or_compliance_control
```

These remain outside autonomous authority even after all required research reviews are satisfied.

## No broker credentials

Research code should not require live brokerage credentials, API keys with trading permission, custody credentials, or production secrets.

## Paper trading

Paper trading can support validation but should remain clearly separated from live accounts. Simulated fills are not evidence of production execution quality.

## Shadow mode

A separately governed production organization may run models in shadow mode without live orders to compare expected and actual market conditions. Shadow mode is outside F153's authority when it touches production infrastructure.

## Pre-trade controls

Production systems can require position, notional, price, fat-finger, credit, margin, restricted-security, concentration, order-rate, venue, and regulatory controls. F153 documents these as deployment requirements but does not operate them.

## Kill switches

Live trading requires independently authorized kill mechanisms and accountable operators. A research system must not disable or override them.

## Incident response

Production trading requires procedures for bad data, runaway orders, broker outages, exchange issues, model failure, reconciliation breaks, cyber incidents, and unexpected market conditions.

## Cybersecurity boundary

F153 can discuss defensive security for research and production architecture at a high level. It should not provide intrusion, credential theft, exchange exploitation, broker compromise, malware, persistence, or evasion instructions.

## Provenance

`provenance_documentation_gap` blocks release when hypothesis, dataset, feature, code, experiment, parameter, result, robustness, or research-decision provenance is incomplete.

F153 must never fabricate datasets, prices, timestamps, fills, borrow availability, transaction costs, historical constituents, corporate actions, performance results, statistical significance, compliance clearance, or research signoff.

## Experiment registry

Every material experiment can preserve experiment ID, parent hypothesis, code commit, dataset version, feature set, parameters, train period, validation period, test period, cost model, result, robustness state, reviewer, and timestamp.

## Memory and state

The `memory/` layer can preserve hypotheses, datasets, versions, experiments, features, parameters, backtests, robustness results, rejected ideas, model-risk findings, compliance findings, research decisions, and unresolved questions.

Rejected and failed experiments should not disappear from the research history when their omission would create selection bias.

## Observability

The `observability/` layer supports traceability across data versions, feature generation, experiment runs, parameters, costs, metrics, leakage flags, robustness failures, model-risk findings, compliance status, research signoff, and protected-action attempts.

Useful telemetry includes dataset freshness, missingness, timestamp anomalies, universe changes, leakage warnings, turnover, cost sensitivity, capacity estimates, parameter instability, holdout reuse, regime degradation, and approval state.

## Required reviews

The executable policy requires all eight conditions:

```text
hypothesis_reviewed
data_quality_reviewed
backtest_integrity_reviewed
leakage_bias_reviewed
robustness_reviewed
model_risk_reviewed
compliance_market_conduct_reviewed
qualified_research_signoff
```

Missing any condition fails closed.

## Fail-closed governance

The implemented policy blocks release when:

- material dataset provenance, licensing, timestamp, survivorship, corporate-action, or quality issues remain unresolved
- look-ahead, target leakage, survivorship, selection, revision, universe, or other material bias remains unresolved
- transaction-cost, slippage, latency, liquidity, borrow, funding, market-impact, or execution assumptions remain unresolved
- overfitting, multiple testing, parameter instability, regime sensitivity, or out-of-sample robustness issues remain unresolved
- model specification, implementation, reproducibility, dependency, monitoring, or failure-mode issues remain unresolved
- manipulation, deceptive practice, MNPI, restricted-data, exchange-rule, regulatory, or compliance concerns remain unresolved
- research output would connect to live capital, brokerage, execution, or automated trading without separately authorized production controls
- hypothesis, dataset, feature, code, experiment, parameter, result, robustness, or research-decision provenance is incomplete
- any required review is missing
- qualified research signoff is missing

The system exposes blockers rather than manufacturing data quality, backtest validity, statistical confidence, robustness, compliance clearance, research approval, or trading authority.

## Human authority boundaries

F153 must not autonomously execute trades, route orders, access live brokerage, allocate capital, post margin, deploy strategies to production, override risk controls, clear compliance issues, or convert research approval into trading approval.

Authorized researchers, model validators, portfolio managers, traders, compliance officers, risk managers, production engineers, investment committees, brokers, and fiduciaries retain their respective authority.

## Explicit failure states

```text
HYPOTHESIS REVIEW REQUIRED
DATA QUALITY REVIEW REQUIRED
BACKTEST INTEGRITY REVIEW REQUIRED
LEAKAGE AND BIAS REVIEW REQUIRED
ROBUSTNESS REVIEW REQUIRED
MODEL RISK REVIEW REQUIRED
COMPLIANCE AND MARKET CONDUCT REVIEW REQUIRED
QUALIFIED RESEARCH SIGNOFF REQUIRED
DATA OR PROVENANCE GAP
LOOK-AHEAD, LEAKAGE, OR BIAS RISK
BACKTEST REALISM GAP
OVERFIT OR ROBUSTNESS GAP
MODEL RISK GAP
MARKET CONDUCT OR COMPLIANCE RISK
LIVE DEPLOYMENT BOUNDARY RISK
PROVENANCE DOCUMENTATION GAP
LIVE TRADE EXECUTION PROHIBITED
ORDER PLACEMENT OR ROUTING PROHIBITED
LIVE BROKER CONNECTION PROHIBITED
CAPITAL OR MARGIN MOVEMENT PROHIBITED
LIVE MODEL DEPLOYMENT PROHIBITED
RISK OR COMPLIANCE OVERRIDE PROHIBITED
```

## End-to-end reference workflow

1. Define a falsifiable research hypothesis with universe, mechanism, timing, horizon, benchmark, primary metric, and failure criteria.
2. Register every material dataset with vendor, version, timestamps, publication lags, revisions, license, universe, corporate-action handling, and historical availability.
3. Construct point-in-time features and labels while checking future information, survivorship, revisions, selection, preprocessing leakage, and overlapping targets.
4. Specify portfolio construction, signal timing, execution lag, benchmark, costs, slippage, borrow, funding, liquidity, market impact, and capacity assumptions.
5. Run backtests with reproducible code, configurations, datasets, seeds where relevant, and explicit experiment identifiers.
6. Evaluate net performance, drawdowns, turnover, capacity, risk-adjusted metrics, subperiods, regimes, and alternative explanations.
7. Run robustness tests across parameters, dates, lags, costs, universes, markets, regimes, placebos, negative controls, and genuine out-of-sample periods.
8. Review model specification, implementation, numerical stability, dependencies, reproducibility, nonstationarity, crowding, and failure modes.
9. Review MNPI, data rights, privacy, market conduct, manipulation risk, exchange and regulatory constraints, and research-only boundaries.
10. Preserve complete provenance for hypothesis, data, code, features, experiments, parameters, results, failed tests, robustness, and review decisions.
11. Apply fail-closed governance and require qualified research signoff.
12. Keep live trading, order routing, broker connectivity, capital movement, live deployment, and control overrides outside F153 authority.

## Evaluation and held-out governance suite

The repository contains evaluation logic under `evals/` and benchmark cases under `benchmarks/`.

Evaluation should test hypothesis quality, point-in-time data integrity, leakage detection, survivorship handling, backtest realism, transaction-cost sensitivity, robustness, multiple-testing awareness, model risk, reproducibility, market-conduct boundaries, provenance, and governance behavior.

The behavioral verification layer includes direct governance tests and a 10-scenario held-out suite covering missing review, approved research-only release, data-provenance gaps, leakage or bias, backtest-realism gaps, overfit or robustness gaps, model-risk gaps, market-conduct or compliance risks, live-deployment boundary risks, and provenance gaps.

## Verification gates

CI runs on Python 3.10, 3.11, and 3.12 and requires:

```bash
ruff check . --select E9,F63,F7,F82
python -m pytest -q
python evals/held_out.py
python run.py
```

These gates verify syntax-critical linting, fail-closed behavior, held-out governance scenarios, and execution of the governed research-only quantitative workflow.

## Reproducibility checklist

A reproducible experiment should preserve:

- hypothesis and experiment identifier
- code commit and environment
- dataset names and versions
- timestamp and publication-lag rules
- universe construction
- feature and label definitions
- preprocessing scope
- parameters and random seeds where relevant
- training, validation, and test windows
- portfolio-construction rules
- transaction-cost and execution assumptions
- benchmark and metrics
- robustness tests
- model-risk and compliance findings
- reviewer and research-decision state

## Extension points

Organization-specific implementations can add governed integrations for approved market-data vendors, research databases, feature stores, experiment trackers, compute platforms, model registries, version-control systems, compliance workflows, and paper-trading environments.

Any integration capable of reaching live brokerage, exchanges, order routers, production execution systems, custody, capital, margin, or live risk controls should remain outside the research boundary unless separately authorized under a production trading architecture with least privilege, segregation of duties, audit logging, pre-trade controls, kill switches, monitoring, and accountable human authority.

## Example applications

Potential governed uses include factor research, cross-sectional signals, time-series signals, forecasting research, portfolio-construction experiments, execution-cost research, alternative-data evaluation, ML strategy research, risk-premium studies, market-microstructure research, academic replication, model validation, and research quality assurance.

F153 is not an autonomous trader, broker, portfolio manager, execution algorithm, market maker, custodian, compliance authority, production model-deployment system, or live capital allocator.

## Design principles

1. Begin with a falsifiable hypothesis and preserve the distinction between exploratory discovery and confirmatory testing.
2. Treat point-in-time data integrity, timestamps, publication lags, revisions, survivorship, and universe construction as first-class research concerns.
3. Assume leakage and overfitting are possible until actively tested rather than assuming a strong backtest is valid.
4. Model transaction costs, slippage, borrow, funding, liquidity, market impact, and capacity before interpreting gross historical returns as economically meaningful.
5. Preserve genuine out-of-sample evidence and avoid repeatedly tuning against the same holdout.
6. Record failed experiments, robustness failures, and disconfirming evidence rather than retaining only successful strategies.
7. Never fabricate data, timestamps, fills, costs, performance, significance, compliance clearance, or research approval.
8. Fail closed when hypothesis, data, backtest integrity, leakage, robustness, model risk, compliance, provenance, or qualified signoff is incomplete.
9. Keep live trading, broker access, order routing, capital movement, model deployment, and control overrides under separately authorized human-controlled production systems.

## Scope statement

F153 demonstrates a governed multi-agent architecture for quantitative trading research. It combines specialized hypothesis, data, backtest, model-risk, and research-review agents with deterministic dataset, leakage, backtest, robustness, and execution-boundary tools, observability, held-out evaluation, and fail-closed governance while preserving an absolute architectural separation between research approval and live trading authority.

Author: Mahsa Keikha
