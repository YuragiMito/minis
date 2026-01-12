# ICM Model — Inversion-Closure Model
#
# ICM — Inversion-Closure Model
#
# Purpose:
# Structural inversion over a fixed circular order.
# This model operates on descriptions, not on time evolution.
#
# Core properties:
#   - Inversion: half-cycle reflection (index + N/2)
#   - Closure: compose(state, depth=2) returns the original state
#
# Notes:
#   - Closure is ORDER-dependent.
#   - Requires even-length ORDER.
#   - No notion of time, causality, or observation.
#   - Deterministic and reversible.

from __future__ import annotations
from typing import List


class ICM:
    """
    ICM (Inversion-Closure Model)
    
    Part of the SELECTION LAYER in MINIS.
    
    Core structure role:
      - Represents reversible inversion (space-like operation)
      - Differences exist between states
      - But does NOT create infinite distinctions
      - Closes at depth=2 (returns to origin)
    
    Structural properties:
      - Inversion: half-cycle reflection on a circular order
      - Closure: depth=2 returns to the origin (ORDER-dependent)
      - Reversible: unlike MIC, inversion can be undone
      - Operates on descriptions, not on state evolution
      - Deterministic: same state and depth always produce same result
    
    Interdependence:
      - Without NSPM (non-selection layer): would create infinite distinctions
      - With NSPM: forms a closed system through opposing forces
      - Complements MIC: MIC is irreversible, ICM is reversible
    
    Design constraints:
      - No interpretation of state meaning
      - No physical or metaphysical claims
    """

    def __init__(self, order: List[str]):
        if not order:
            raise ValueError("order must be non-empty")
        if len(set(order)) != len(order):
            raise ValueError("order must contain unique states")
        if len(order) % 2 != 0:
            raise ValueError(
                f"ICM requires even N for half-cycle inversion, got N={len(order)}"
            )

        self.order = list(order)
        self.N = len(order)
        self.index = {s: i for i, s in enumerate(order)}

    def invert_once(self, state: str) -> str:
        """
        Single inversion: half-cycle reflection.

        Maps:
            index i → (i + N//2) mod N
        
        This is a reversible operation:
        - Applying it twice returns to the origin
        - It represents spatial inversion, not temporal evolution
        """
        if state not in self.index:
            raise KeyError(f"Unknown state: {state!r}")

        i = self.index[state]
        return self.order[(i + self.N // 2) % self.N]

    def compose(self, state: str, depth: int) -> str:
        """
        Compose `depth` inversions.

        depth semantics:
          - depth = 0 : identity (returns state unchanged)
          - depth = 1 : single inversion (half-cycle jump)
          - depth = 2 : closure (returns to origin)
          - depth > 2 : continues alternating pattern
        
        Key insight:
          Closure at depth=2 prevents infinite expansion of distinctions.
          This is a core mechanism for forming a closed system.

        Note:
        Closure (depth=2 returns to origin) is ORDER-dependent.
        """
        if not isinstance(depth, int):
            raise TypeError(f"depth must be int, got {type(depth).__name__}")
        if depth < 0:
            raise ValueError(f"depth must be >= 0, got {depth}")
        if state not in self.index:
            raise KeyError(f"Unknown state: {state!r}")

        s = state
        for _ in range(depth):
            s = self.invert_once(s)
        return s

    def closure_holds(self) -> bool:
        """
        Verify closure property for the entire ORDER.

        Returns True iff compose(s, 2) == s for all states.
        
        This verifies that the ORDER structure supports
        the closure mechanism that prevents unbounded expansion.
        """
        for s in self.order:
            if self.compose(s, depth=2) != s:
                return False
        return True

    def __repr__(self) -> str:
        return "ICM(inversion-closure model)"
