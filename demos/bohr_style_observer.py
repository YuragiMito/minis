# Bohr-Style Observer (MIC ↔ NSPM Mode Switch)

from __future__ import annotations
from dataclasses import dataclass
from typing import Any, Dict, Optional, Protocol, Literal

Mode = Literal["MIC", "NSPM"]


class MICLike(Protocol):
    def next(self, state: Any) -> Any: ...


class ICMLike(Protocol):
    def compose(self, state: Any, depth: int) -> Any: ...


@dataclass(slots=True)
class BohrComplementarity:
    """
    MIC ↔ NSPM observation mode switch.

    Modes:
      - MIC:  Deterministic structural description (decisive)
      - NSPM: Non-selective boundary (all states equivalent)

    Properties:
      - Only one mode can be active at a time
      - Observation switches to MIC
      - Unobservation returns to NSPM

    Design constraints:
      - No physical interpretation
      - No state mutation
      - NSPM is represented as a mode, not as an object
    """

    mic: MICLike
    icm: Optional[ICMLike] = None
    _mode: Mode = "NSPM"  # default: unobserved

    @property
    def mode(self) -> Mode:
        """Current observation mode (read-only)."""
        return self._mode

    def observe(self) -> None:
        """Enter MIC mode (observation)."""
        self._mode = "MIC"

    def unobserve(self) -> None:
        """Return to NSPM mode (non-observation)."""
        self._mode = "NSPM"

    def describe(self, state: Any, *, inversion_depth: int = 1) -> Dict[str, Any]:
        """
        Describe the system according to the active mode.

        MIC mode:
          - state
          - next (via MIC)
          - inverted (via ICM, optional)

        NSPM mode:
          - all states treated as equivalent
        """
        if not isinstance(inversion_depth, int):
            raise TypeError(
                f"inversion_depth must be int, got {type(inversion_depth).__name__}"
            )
        if inversion_depth < 0:
            raise ValueError(
                f"inversion_depth must be >= 0, got {inversion_depth}"
            )

        if self._mode == "MIC":
            next_state = self.mic.next(state)

            result: Dict[str, Any] = {
                "mode": "MIC",
                "state": state,
                "next": next_state,
            }

            if self.icm is not None:
                result["inverted"] = self.icm.compose(state, inversion_depth)
                result["inversion_depth"] = inversion_depth

            return result

        # NSPM mode: boundary condition
        return {
            "mode": "NSPM",
            "state": state,
            "equivalent": True,
            "description": "all states equivalent; no distinction",
        }