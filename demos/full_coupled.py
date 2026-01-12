# demos/full_coupled.py
# MIC–ICM–NSPM Interdependent System (MINIS)
# Full demonstration with extensions

"""
⚠️ STRUCTURAL ANALOGY ONLY ⚠️
This file contains exploratory demonstrations.
It makes NO claims about physical systems.
All physical-sounding names (Bohr, Einstein, time, etc.)
are used strictly as structural or pedagogical analogies.
"""

from __future__ import annotations
from dataclasses import dataclass
from typing import List, Dict, Tuple
import math

# ============================================================
# ORDER (64-state cycle)
# ============================================================
# This 64-state structure was inspired by examining the I Ching
# (易経) hexagram arrangement. MINIS uses only the structural
# pattern, not the symbolic or interpretive meaning.
# The I Ching itself retains its own meaning and value.
# ============================================================

ORDER: List[str] = [
    "111111","111110","111100","111101","111010","111011","111001","111000",
    "110000","110001","110011","110010","110101","110100","110110","110111",
    "101111","101110","101100","101101","101010","101011","101001","101000",
    "100000","100001","100011","100010","100101","100100","100110","100111",
    "000000","000001","000011","000010","000101","000100","000110","000111",
    "001111","001110","001100","001101","001010","001011","001001","001000",
    "010000","010001","010011","010010","010101","010100","010110","010111",
    "011111","011110","011100","011101","011010","011011","011001","011000",
]

# ============================================================
# Utilities
# ============================================================

def hamming(a: str, b: str) -> int:
    if len(a) != len(b):
        raise ValueError("hamming: length mismatch")
    return sum(x != y for x, y in zip(a, b))


# ============================================================
# MIC - Selection Layer (Forward Progression)
# ============================================================

class MIC:
    """
    Minimal Invariant Cycle
    
    Part of the selection layer:
    - Differences exist
    - Forward progression (one-way)
    - Closes through circularity (returns to origin after N steps)
    - Does not expand infinitely
    """

    def __init__(self, order: List[str]):
        self.order = list(order)
        self.N = len(order)
        self.index = {s: i for i, s in enumerate(order)}

    def next(self, state: str) -> str:
        return self.order[(self.index[state] + 1) % self.N]


# ============================================================
# ICM - Selection Layer (Reversible Inversion)
# ============================================================

class ICM:
    """
    Inversion-Closure Model
    
    Part of the selection layer:
    - Differences exist
    - Reversible inversion
    - Closes at depth=2 (returns to origin)
    - Does not create infinite distinctions
    """

    def __init__(self, order: List[str]):
        self.order = list(order)
        self.N = len(order)
        self.index = {s: i for i, s in enumerate(order)}

    def invert_once(self, state: str) -> str:
        i = self.index[state]
        return self.order[(i + self.N // 2) % self.N]

    def compose(self, state: str, depth: int) -> str:
        if depth < 0:
            raise ValueError("depth must be >= 0")
        s = state
        for _ in range(depth):
            s = self.invert_once(s)
        return s


# ============================================================
# NSPM - Non-Selection Layer (Boundary)
# ============================================================

class NSPM:
    """
    Non-Selective Phase Model
    
    Represents the non-selection layer:
    - No differences
    - Infinite possibility
    - Acts as opposing force to selection
    - Prevents unbounded expansion
    
    This is a boundary declaration, not an equality detector.
    """

    def is_equivalent(self, a, b) -> bool:
        """Always returns True (boundary condition)."""
        return True


# ============================================================
# Coupled Model (core)
# ============================================================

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
    Coupled execution model.
    
    Demonstrates interdependence:
    - MIC: forward progression (closes through circularity)
    - ICM: reversible inversion (closes at depth=2)
    - NSPM: non-selection (boundary, prevents expansion)
    - Together: closed system
    """

    def __init__(self, order: List[str]):
        self.mic = MIC(order)
        self.icm = ICM(order)
        self.nspm = NSPM()

    def run(self, start: str, steps: int, depth_schedule) -> List[StepRecord]:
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


# ============================================================
# Extensions (structural analogies)
# ============================================================

class BohrObserver:
    """
    Bohr-style complementarity observer (structural analogy).
    
    Demonstrates context-dependent description.
    This is NOT a claim about quantum mechanics.
    """

    def __init__(self, coupled: CoupledModel):
        self.c = coupled

    def measure(self, state: str, basis: str, depth: int = 1) -> Tuple[str, str]:
        if basis not in ("A", "B"):
            raise ValueError("basis must be 'A' or 'B'")

        if basis == "A":
            outcome = state[:3]
            post = self.c.icm.compose(state, depth)
        else:
            outcome = state[3:]
            post = self.c.icm.compose(self.c.icm.invert_once(state), depth)

        return outcome, post


@dataclass(frozen=True)
class RelativityParams:
    v: float  # 0 <= v < 1


class EinsteinClock:
    """
    Einstein-style time dilation mapping (structural analogy).
    
    Demonstrates different rates of MIC progression.
    This is NOT a claim about special relativity.
    """

    def __init__(self, coupled: CoupledModel, params: RelativityParams):
        if not (0.0 <= params.v < 1.0):
            raise ValueError("v must satisfy 0 <= v < 1")

        self.c = coupled
        self.v = params.v
        self.gamma = 1.0 / math.sqrt(1.0 - self.v * self.v)

    def mic_steps_from_proper_time(self, t: int) -> int:
        tau = t / self.gamma
        return int(round(tau))


def time_depth_grid(coupled: CoupledModel, start: str, t_max: int, depth_max: int):
    """Visualization helper: time × depth grid of Hamming distances."""
    grid: List[List[int]] = []
    s0 = start

    for t in range(t_max + 1):
        s_t = s0
        for _ in range(t):
            s_t = coupled.mic.next(s_t)

        row: List[int] = []
        for depth in range(depth_max + 1):
            s_td = coupled.icm.compose(s_t, depth)
            row.append(hamming(s_t, s_td))
        grid.append(row)

    return grid


# ============================================================
# Demo
# ============================================================

def main() -> None:
    coupled = CoupledModel(ORDER)

    print("=" * 70)
    print("MINIS: Core Structure")
    print("=" * 70)
    print()
    print("【Selection Layer】 MIC + ICM")
    print("  - Differences exist, subject exists")
    print("  - MIC: forward progression (closes through circularity)")
    print("  - ICM: reversible inversion (closes at depth=2)")
    print()
    print("【Non-Selection Layer】 NSPM")
    print("  - No differences, infinite possibility")
    print("  - Opposing force to selection")
    print("  - Prevents unbounded expansion")
    print()
    print("【Interdependence】")
    print("  - Without NSPM: selection would expand infinitely")
    print("  - Without MIC/ICM: nothing would be determined")
    print("  - Together: closed system")
    print()
    print("=" * 70)
    print()

    # Core verification
    print("=== Core Structure Verification ===")
    print()
    
    # MIC circularity
    state = ORDER[0]
    for _ in range(len(ORDER)):
        state = coupled.mic.next(state)
    print(f"MIC circularity (64 steps → origin): {state == ORDER[0]}")
    
    # ICM closure
    all_close = all(coupled.icm.compose(s, 2) == s for s in ORDER)
    print(f"ICM closure (depth=2 → origin):      {all_close}")
    
    # NSPM boundary
    print(f"NSPM equivalence (always True):       {coupled.nspm.is_equivalent('A', 'B')}")
    print()

    # Extensions (structural analogies)
    print("=" * 70)
    print("Extensions (Structural Analogies)")
    print("=" * 70)
    print()

    print("=== Bohr-style observer (context-dependent description) ===")
    bohr = BohrObserver(coupled)
    state = ORDER[0]
    outA, postA = bohr.measure(state, basis="A", depth=1)
    outB, postB = bohr.measure(state, basis="B", depth=1)
    print(f"  Basis A: outcome={outA}, post-state={postA}")
    print(f"  Basis B: outcome={outB}, post-state={postB}")
    print("  → Different bases yield different results")
    print()

    print("=== Einstein-style clock (rate variation) ===")
    fast = EinsteinClock(coupled, RelativityParams(v=0.0))
    slow = EinsteinClock(coupled, RelativityParams(v=0.8))
    print("  Proper time → MIC steps:")
    for t in (0, 8, 16, 32):
        print(
            f"    t={t:>2}  fast={fast.mic_steps_from_proper_time(t):>2}  "
            f"slow={slow.mic_steps_from_proper_time(t):>2}"
        )
    print("  → Different rates, same structure")
    print()

    print("=== Coupled run (MIC + ICM with varying depth) ===")
    records = coupled.run(
        start=ORDER[0],
        steps=5,
        depth_schedule=lambda t: t % 3,
    )
    for r in records:
        print(f"  t={r.t} depth={r.depth} state={r.state_in} → mic={r.mic_next} icm={r.icm_out}")
    print()
    
    print("=" * 70)
    print("Note:")
    print("  All extensions are STRUCTURAL ANALOGIES.")
    print("  They demonstrate structural properties,")
    print("  not physical or metaphysical claims.")
    print("=" * 70)


if __name__ == "__main__":
    main()
