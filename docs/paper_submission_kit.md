# VulnBot Paper Submission Kit

This document helps you turn project outputs into submission-ready research material.

## 1) Suggested Manuscript Structure

1. Abstract
2. Introduction
3. Background and Related Work
4. Method (Multi-Agent Framework)
5. Experimental Setup
6. Results and Analysis
7. Ablation Study
8. Limitations and Ethics
9. Conclusion

## 2) Abstract Template

Use this concise structure:

- Problem: What gap in autonomous penetration testing is unresolved?
- Method: What does VulnBot introduce technically?
- Result: What improvements were observed and how measured?
- Impact: Why does this matter for security automation?

Example skeleton:

```text
Autonomous penetration testing remains limited by [problem].
We propose VulnBot, a [method summary] with [key technical detail].
Across [benchmark scope], VulnBot achieves [key metrics] compared with [baselines].
These results indicate [impact statement].
```

## 3) Experiment and Ablation Checklist

- Baselines defined and justified.
- Dataset/targets described with selection criteria.
- Metric definitions are explicit and reproducible.
- Hyperparameters and prompts are versioned.
- Ablations include at least:
  - without role collaboration
  - without RAG
  - different interaction budgets
- Error analysis includes false positives and missed findings.

## 4) Reproducibility Package

Before submission, prepare:

- `requirements.txt` and environment notes.
- configuration examples with sensitive fields redacted.
- seed settings and run scripts.
- raw logs and summarized result tables.
- README section mapping commands to each paper table/figure.

## 5) Venue-Oriented Positioning

When drafting the introduction and discussion:

- Emphasize system novelty: role collaboration and automation loop design.
- Emphasize empirical value: robustness across heterogeneous targets.
- State practical boundaries clearly to improve reviewer trust.

## 6) Rebuttal Preparation

Prepare a quick-response file for likely reviewer questions:

- "How fair are baseline comparisons?"
- "How do you control for model stochasticity?"
- "How generalizable are the benchmark targets?"
- "What are the ethical and misuse safeguards?"

For each question, pre-link a figure/table/log location to reduce response time.
