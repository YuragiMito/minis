# Output Formatting (Lossy Projection)

from __future__ import annotations

import json
from typing import Any, Dict


class ClassicalProjection:
    """
    Lossy mapping from internal descriptions to human-readable output.
    Information loss is intentional and structural.
    """

    def __init__(self, *, summary_max_chars: int = 400):
        self.summary_max_chars = summary_max_chars

    def project(self, description: Any) -> Dict[str, Any]:
        """
        Project an internal description into a classical-readable form.

        Output schema is intentionally simple and stable.
        """
        return {
            "label": self._label_from_mode(description),
            "summary": self._safe_summary(description),
        }

    def _label_from_mode(self, description: Any) -> str:
        """
        Extract label from description.

        The label depends only on internal 'mode' if present.
        No external interpretation is introduced.
        """
        if isinstance(description, dict) and "mode" in description:
            return str(description["mode"])
        return "unknown"

    def _safe_summary(self, description: Any) -> str:
        """
        Generate a lossy, safe textual summary.

        Any failure to serialize falls back to repr().
        """
        try:
            text = json.dumps(
                description,
                ensure_ascii=False,
                sort_keys=True,
                default=str,
            )
        except (TypeError, OverflowError, ValueError):
            text = repr(description)

        if len(text) > self.summary_max_chars:
            return text[: self.summary_max_chars] + "…"
        return text