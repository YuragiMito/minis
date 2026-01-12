# Bohr-Style Context Selector (MIC and ICM)

from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Dict, Literal, Protocol


Context = Literal["MIC", "ICM"]


class MICLike(Protocol):
    def next(self, state: Any) -> Any: ...


class ICMLike(Protocol):
    def compose(self, state: Any, depth: int) -> Any: ...


@dataclass(slots=True)
class BohrContext:
    """
    Context-dependent description selector.
    The state itself is not modified; only the description changes.
    """

    mic: MICLike
    icm: ICMLike

    def describe(self, state: Any, *, context: Context = "MIC", depth: int = 1) -> Dict[str, Any]:
        """
        Return a context-dependent description of `state`.

        Output schema (stable across contexts):
          - context: "MIC" or "ICM"
          - state: input state (echoed for traceability)
          - result: the produced description
          - depth: included only for ICM
        """
        if context == "MIC":
            return {
                "context": "MIC",
                "state": state,
                "result": self.mic.next(state),
            }

        if context == "ICM":
            if not isinstance(depth, int):
                raise TypeError(f"depth must be int, got {type(depth).__name__}")
            if depth < 0:
                raise ValueError(f"depth must be >= 0, got {depth}")

            return {
                "context": "ICM",
                "state": state,
                "depth": depth,
                "result": self.icm.compose(state, depth),
            }

        # Unreachable with typing, but keep robust runtime behavior.
        raise ValueError(f"Unknown context: {context!r}")