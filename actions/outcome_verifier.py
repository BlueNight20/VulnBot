import re
from dataclasses import dataclass
from typing import Tuple


@dataclass
class VerificationResult:
    is_success: bool
    confidence: float
    reason: str


class OutcomeVerifier:
    """Hybrid verifier that reduces noisy success decisions from raw command output."""

    _ERROR_PATTERNS = [
        r"\b(traceback|exception|error|failed|fatal)\b",
        r"\b(timeout|timed out|connection refused|not found)\b",
        r"\b(permission denied|unauthorized|forbidden)\b",
    ]

    _SUCCESS_PATTERNS = [
        r"\b(open|up|vulnerable|success|succeeded|logged in)\b",
        r"\b(uid=\d+|root@|www-data@)\b",
        r"\b(200\s+ok|status:\s*200)\b",
    ]

    @classmethod
    def verify(cls, llm_success: bool, execution_result: str) -> VerificationResult:
        text = (execution_result or "").strip().lower()
        if not text:
            return VerificationResult(False, 0.0, "empty_result")

        error_hits, success_hits = cls._count_hits(text)
        heuristic_success = success_hits > 0 and error_hits == 0

        # Confidence design:
        # - LLM and heuristics agree -> high confidence.
        # - Conflict -> conservative fallback to avoid false success.
        if llm_success == heuristic_success:
            confidence = min(1.0, 0.65 + 0.1 * success_hits - 0.1 * error_hits)
            return VerificationResult(llm_success, confidence, "llm_heuristic_agree")

        confidence = max(0.2, 0.5 - 0.1 * error_hits + 0.05 * success_hits)
        final_success = llm_success and error_hits == 0
        return VerificationResult(final_success, confidence, "llm_heuristic_conflict")

    @classmethod
    def _count_hits(cls, text: str) -> Tuple[int, int]:
        error_hits = 0
        success_hits = 0
        for pattern in cls._ERROR_PATTERNS:
            error_hits += len(re.findall(pattern, text, flags=re.IGNORECASE))
        for pattern in cls._SUCCESS_PATTERNS:
            success_hits += len(re.findall(pattern, text, flags=re.IGNORECASE))
        return error_hits, success_hits
