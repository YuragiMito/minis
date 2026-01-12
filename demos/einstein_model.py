# Einstein Model — Observer-Independent State and Deterministic Evolution

from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Dict, Iterable, List


@dataclass(slots=True)
class EinsteinModel:
    """
    Einstein-style model.

    Design constraints:
      - state has observer-independent reality
      - measurement reads state; it does not create it
      - evolution is deterministic and independent of measurement
    """

    order: List[Any]

    def __post_init__(self) -> None:
        if not self.order:
            raise ValueError("order must be a non-empty sequence")

        # Enforce uniqueness to make state→index mapping unambiguous
        if len(set(self.order)) != len(self.order):
            raise ValueError("order must contain unique states")

        self._index = {state: i for i, state in enumerate(self.order)}

    def measure(self, state: Any) -> Dict[str, Any]:
        """
        Read out properties of the given state without modifying it.
        """
        if state not in self._index:
            raise KeyError(f"Unknown state: {state!r}")

        return {
            "state": state,
            "index": self._index[state],
        }

    def evolve(self, state: Any) -> Any:
        """
        Deterministic local evolution, independent of observation.
        """
        if state not in self._index:
            raise KeyError(f"Unknown state: {state!r}")

        i = self._index[state]
        return self.order[(i + 1) % len(self.order)]
