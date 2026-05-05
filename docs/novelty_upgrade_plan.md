# Novelty Upgrade Plan for Paper Submission

This file defines concrete novelty claims that can be validated experimentally.

## N1: Hybrid Outcome Verification (Implemented)

- Code:
  - `actions/outcome_verifier.py`
  - `actions/planner.py`
- Claim:
  - A dual-signal verifier (LLM + log heuristics) reduces incorrect "task-success" decisions.
- Measurement:
  - Compare single-judge baseline vs HOV on the same benchmark set.
  - Report false-success rate and downstream plan recovery quality.

## N2: Adaptive Interaction Budget (Implemented)

- Idea:
  - If verifier confidence is low, grant additional interactions to the current role.
  - Current implementation allows up to two extra iterations per role.
- Expected gain:
  - Better efficiency-quality tradeoff under fixed total token budget.

## N3: Cross-Role Evidence Packets (Implemented)

- Idea:
  - Each role emits a compact evidence packet from recent successful tasks for the next role.
  - Packets are merged and appended into downstream planning context.
- Expected gain:
  - Less duplicated probing and more stable multi-step exploitation chains.

## Minimal Experiment Matrix

Use at least three settings:

1. Baseline (current repository behavior)
2. Baseline + HOV
3. Baseline + HOV + N2
4. Baseline + HOV + N2 + N3

Report:

- task completion rate
- valid finding count
- false-success rate
- average runtime
- average interaction count
