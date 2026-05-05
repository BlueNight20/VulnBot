import argparse
import csv
import json
from collections import defaultdict
from dataclasses import dataclass
from statistics import mean
from typing import Dict, List


@dataclass
class Trial:
    variant: str
    task_completed: int
    valid_findings: int
    false_success: int
    runtime_sec: float
    interactions: int


def load_trials(path: str) -> List[Trial]:
    with open(path, "r", encoding="utf-8") as f:
        raw = json.load(f)

    trials = []
    for item in raw:
        trials.append(
            Trial(
                variant=item["variant"],
                task_completed=int(item["task_completed"]),
                valid_findings=int(item["valid_findings"]),
                false_success=int(item["false_success"]),
                runtime_sec=float(item["runtime_sec"]),
                interactions=int(item["interactions"]),
            )
        )
    return trials


def aggregate(trials: List[Trial]) -> Dict[str, Dict[str, float]]:
    grouped: Dict[str, List[Trial]] = defaultdict(list)
    for t in trials:
        grouped[t.variant].append(t)

    out: Dict[str, Dict[str, float]] = {}
    for variant, items in grouped.items():
        n = len(items)
        out[variant] = {
            "n": n,
            "task_completion_rate": mean([x.task_completed for x in items]),
            "valid_findings": mean([x.valid_findings for x in items]),
            "false_success_rate": mean([x.false_success for x in items]),
            "avg_runtime_sec": mean([x.runtime_sec for x in items]),
            "avg_interactions": mean([x.interactions for x in items]),
        }
    return out


def write_csv(path: str, rows: Dict[str, Dict[str, float]]) -> None:
    fields = [
        "variant",
        "n",
        "task_completion_rate",
        "valid_findings",
        "false_success_rate",
        "avg_runtime_sec",
        "avg_interactions",
    ]
    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        for variant, stats in sorted(rows.items()):
            row = {"variant": variant}
            row.update(stats)
            writer.writerow(row)


def write_markdown(path: str, rows: Dict[str, Dict[str, float]]) -> None:
    header = (
        "| Variant | n | Task Completion | Valid Findings | False Success | Avg Runtime (s) | Avg Interactions |\n"
        "|---|---:|---:|---:|---:|---:|---:|\n"
    )
    lines = [header]
    for variant, s in sorted(rows.items()):
        line = (
            f"| {variant} | {int(s['n'])} | {s['task_completion_rate']:.3f} | "
            f"{s['valid_findings']:.3f} | {s['false_success_rate']:.3f} | "
            f"{s['avg_runtime_sec']:.2f} | {s['avg_interactions']:.2f} |\n"
        )
        lines.append(line)

    with open(path, "w", encoding="utf-8") as f:
        f.write("".join(lines))


def main() -> None:
    parser = argparse.ArgumentParser(description="Aggregate novelty experiment results")
    parser.add_argument("--input", required=True, help="Input JSON file")
    parser.add_argument("--out-csv", default="experiment/results/novelty_summary.csv")
    parser.add_argument("--out-md", default="experiment/results/novelty_summary.md")
    args = parser.parse_args()

    trials = load_trials(args.input)
    rows = aggregate(trials)
    write_csv(args.out_csv, rows)
    write_markdown(args.out_md, rows)
    print(f"Wrote CSV: {args.out_csv}")
    print(f"Wrote Markdown: {args.out_md}")


if __name__ == "__main__":
    main()
