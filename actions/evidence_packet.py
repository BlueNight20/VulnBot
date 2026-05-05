from typing import List

from db.models.task_model import Task


def build_evidence_packet(role_name: str, finished_tasks: List[Task], max_items: int = 3) -> str:
    """Build a compact evidence packet for downstream roles."""
    if not finished_tasks:
        return ""

    selected = finished_tasks[-max_items:]
    lines = [f"source_role={role_name}"]
    for idx, task in enumerate(selected, start=1):
        instruction = (task.instruction or "").strip().replace("\n", " ")
        result = (task.result or "").strip().replace("\n", " ")
        if len(result) > 240:
            result = result[:240] + "..."
        lines.append(f"evidence_{idx}_task={instruction}")
        lines.append(f"evidence_{idx}_result={result}")
    return "\n".join(lines)


def merge_evidence_packet(previous_packet: str, current_packet: str) -> str:
    if not previous_packet:
        return current_packet
    if not current_packet:
        return previous_packet
    return previous_packet + "\n\n" + current_packet
