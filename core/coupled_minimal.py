# core/coupled_minimal.py
# MIC–ICM–NSPM Interdependent System (MINIS)
# Core / Minimal implementation (paper-aligned)

from __future__ import annotations
from dataclasses import dataclass
from typing import List, Dict, Callable


# ---------- Utilities ----------
def hamming(a: str, b: str) -> int:
    if len(a) != len(b):
        raise ValueError("hamming: length mismatch")
    return sum(x != y for x, y in zip(a, b))


# ---------- MIC ----------
class MIC:
    """
    MIC (Minimal Invariant Cycle)

    - Invariant: circular structure does not change
    - Time-like: deterministic forward progression
    - No interpretation of state
    """

    def __init__(self, order: List[str]):
        if not order:
            raise ValueError("order must be non-empty")
        if len(set(order)) != len(order):
            raise ValueError("order must contain unique states")

        self.order = list(order)
        self.N = len(order)
        self.index = {s: i for i, s in enumerate(order)}

    def next(self, state: str) -> str:
        return self.order[(self.index[state] + 1) % self.N]

    def prev(self, state: str) -> str:
        return self.order[(self.index[state] - 1) % self.N]


# ---------- ICM ----------
class ICM:
    """
    ICM (Inversion-Closure Model)

    - Inversion: half-cycle reflection (index + N//2)
    - Closure: compose(state, 2) == state (ORDER-dependent)
    - Space-like: operates on descriptions, not time
    """

    def __init__(self, order: List[str]):
        if not order:
            raise ValueError("order must be non-empty")
        if len(set(order)) != len(order):
            raise ValueError("order must contain unique states")

        self.order = list(order)
        self.N = len(order)
        self.index = {s: i for i, s in enumerate(order)}

    def invert_once(self, state: str) -> str:
        i = self.index[state]
        return self.order[(i + self.N // 2) % self.N]

    def compose(self, state: str, depth: int) -> str:
        if not isinstance(depth, int):
            raise TypeError("depth must be int")
        if depth < 0:
            raise ValueError("depth must be >= 0")

        s = state
        for _ in range(depth):
            s = self.invert_once(s)
        return s

    def closure_holds(self) -> bool:
        return all(self.compose(s, 2) == s for s in self.order)


# ---------- NSPM ----------
class NSPM:
    """
    NSPM (Non-Selective Phase Model)

    Boundary condition:
    - All states are structurally equivalent
    - No selection, no preference, no distinction

    NSPM declares equivalence unconditionally.
    Detection of equality is NOT its responsibility.
    """

    def is_equivalent(self, a, b) -> bool:
        return True

    def __repr__(self):
        return "NSPM(boundary: all states equivalent)"


# ---------- Coupled (Minimal) ----------
@dataclass(frozen=True)
class StepRecord:
    t: int
    depth: int
    state_in: str
    mic_next: str
    icm_out: str
    h_mic: int
    h_icm: int


class CoupledModel:
    """
    Minimal coupling of MIC / ICM / NSPM.

    Demonstrates interdependence only.
    No Bohr observer.
    No Einstein clock.
    No visualization.
    """

    def __init__(self, order: List[str]):
        self.mic = MIC(order)
        self.icm = ICM(order)
        self.nspm = NSPM()

        if not self.icm.closure_holds():
            raise ValueError("ICM closure does not hold (ORDER-dependent)")

    def run(
        self,
        start: str,
        steps: int,
        depth_schedule: Callable[[int], int],
    ) -> List[StepRecord]:

        if start not in self.mic.index:
            raise ValueError("start state not in ORDER")
        if steps < 0:
            raise ValueError("steps must be >= 0")

        out: List[StepRecord] = []
        s = start

        for t in range(steps):
            depth = int(depth_schedule(t))
            mic_next = self.mic.next(s)
            icm_out = self.icm.compose(mic_next, depth)

            out.append(
                StepRecord(
                    t=t,
                    depth=depth,
                    state_in=s,
                    mic_next=mic_next,
                    icm_out=icm_out,
                    h_mic=hamming(s, mic_next),
                    h_icm=hamming(mic_next, icm_out),
                )
            )
            s = mic_next

        return out
