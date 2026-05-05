# Experiment Quickstart for Novelty Validation

This guide generates a reproducible comparison table for:

- `baseline`
- `baseline+hov`
- `baseline+hov+n2`
- `baseline+hov+n2+n3`

## 1) Prepare trial records

Use JSON array format. Reference file:

- `experiment/results/novelty_trials.sample.json`

Required fields per trial:

- `variant`
- `task_completed` (0 or 1)
- `valid_findings` (integer)
- `false_success` (0 or 1)
- `runtime_sec` (float)
- `interactions` (integer)

## 2) Run aggregation

```bash
# Aggregate sample trials into paper-ready tables
python3 experiment/novelty_benchmark.py \
  --input experiment/results/novelty_trials.sample.json \
  --out-csv experiment/results/novelty_summary.csv \
  --out-md experiment/results/novelty_summary.md
```

## 3) Output artifacts

- `experiment/results/novelty_summary.csv`
- `experiment/results/novelty_summary.md`

The markdown file can be pasted directly into the paper draft or appendix.
