# demos/full_coupled.py
# MIC–ICM–NSPM Interdependent System (MINIS)
# Full coupled demonstration (all extensions)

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
# ORDER (example 64-state cycle)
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
# MIC
# ============================================================

class MIC:
    """Minimal Invariant Cycle"""

    def __init__(self, order: List[str]):
        self.order = list(order)
        self.N = len(order)
        self.index = {s: i for i, s in enumerate(order)}

    def next(self, state: str) -> str:
        return self.order[(self.index[state] + 1) % self.N]


# ============================================================
# ICM
# ============================================================

class ICM:
    """Inversion-Closure Model"""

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
# NSPM
# ============================================================

class NSPM:
    """
    Non-Selective Phase Model
    Boundary declaration only.
    """

    def is_equivalent(self, a, b) -> bool:
        return True


# ============================================================
# Coupled Model (full)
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
    Full coupled execution model.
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
# Bohr-style observer (structural analogy)
# ============================================================

class BohrObserver:
    """
    Complementarity-style structural observer.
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


# ============================================================
# Einstein-style clock (structural mapping)
# ============================================================

@dataclass(frozen=True)
class RelativityParams:
    v: float  # 0 <= v < 1


class EinsteinClock:
    """
    Structural mapping of time dilation.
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


# ============================================================
# Time × Depth grid (visualization helper)
# ============================================================

def time_depth_grid(coupled: CoupledModel, start: str, t_max: int, depth_max: int):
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
# Demo / smoke run
# ============================================================

def main() -> None:
    coupled = CoupledModel(ORDER)

    print("=== Basic checks ===")
    print("NSPM equivalence:", coupled.nspm.is_equivalent("A", "B"))

    print("\n=== Bohr observer demo ===")
    bohr = BohrObserver(coupled)
    state = ORDER[0]
    outA, postA = bohr.measure(state, basis="A", depth=1)
    outB, postB = bohr.measure(state, basis="B", depth=1)
    print("A:", outA, postA)
    print("B:", outB, postB)

    print("\n=== Einstein clock demo ===")
    fast = EinsteinClock(coupled, RelativityParams(v=0.0))
    slow = EinsteinClock(coupled, RelativityParams(v=0.8))
    for t in (0, 8, 16, 32):
        print(
            f"t={t:>2}  fast={fast.mic_steps_from_proper_time(t):>2}  "
            f"slow={slow.mic_steps_from_proper_time(t):>2}"
        )

    print("\n=== Coupled run demo ===")
    records = coupled.run(
        start=ORDER[0],
        steps=5,
        depth_schedule=lambda t: t % 3,
    )
    for r in records:
        print(r)


if __name__ == "__main__":
    main()
