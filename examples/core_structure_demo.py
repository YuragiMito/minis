# Core Structure Demonstration
# MIC–ICM–NSPM Interdependent System (MINIS)
#
# Purpose:
# Demonstrate the core structure of MINIS:
#   - Selection layer (MIC/ICM) closes through circularity
#   - Non-selection layer (NSPM) provides opposing force
#   - Together they form a closed system

from __future__ import annotations
from dataclasses import dataclass
from typing import List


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
    """Hamming distance between two binary strings."""
    if len(a) != len(b):
        raise ValueError("hamming: length mismatch")
    return sum(x != y for x, y in zip(a, b))


# ============================================================
# MIC - Selection Layer (Forward Progression)
# ============================================================

class MIC:
    """
    Minimal Invariant Cycle
    
    Represents forward progression in the selection layer.
    - Differences exist
    - Subject exists
    - Forward motion (one-way)
    - But closes through circularity (does not expand infinitely)
    """

    def __init__(self, order: List[str]):
        self.order = list(order)
        self.N = len(order)
        self.index = {s: i for i, s in enumerate(order)}

    def next(self, state: str) -> str:
        """Forward step. Returns to origin after N steps."""
        return self.order[(self.index[state] + 1) % self.N]


# ============================================================
# ICM - Selection Layer (Reversible Inversion)
# ============================================================

class ICM:
    """
    Inversion-Closure Model
    
    Represents reversible inversion in the selection layer.
    - Differences exist
    - Inversion is reversible
    - But closes at depth=2 (does not create infinite distinctions)
    """

    def __init__(self, order: List[str]):
        self.order = list(order)
        self.N = len(order)
        self.index = {s: i for i, s in enumerate(order)}

    def invert_once(self, state: str) -> str:
        """Single inversion: half-cycle reflection."""
        i = self.index[state]
        return self.order[(i + self.N // 2) % self.N]

    def compose(self, state: str, depth: int) -> str:
        """
        Compose inversions.
        Closes at depth=2 (returns to origin).
        """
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
    
    Represents the non-selection layer.
    - No differences
    - Infinite possibility (any coordinate possible)
    - Acts as opposing force to selection
    - Prevents unbounded expansion
    
    This is NOT an equality detector.
    It is a boundary declaration.
    """

    def is_equivalent(self, a, b) -> bool:
        """
        Unconditional equivalence declaration.
        Always returns True.
        
        Represents the non-selection layer where
        all states are structurally equivalent.
        """
        return True


# ============================================================
# Coupled Model
# ============================================================

@dataclass(frozen=True)
class StepRecord:
    """Record of a single coupled step."""
    t: int
    state: str
    mic_next: str
    icm_d1: str
    icm_d2: str
    nspm_equiv: bool


class CoupledModel:
    """
    Coupled execution of MIC, ICM, and NSPM.
    
    Demonstrates the interdependence:
    - MIC provides forward progression (closes through circularity)
    - ICM provides inversion (closes at depth=2)
    - NSPM provides non-selection (boundary condition)
    - Together they form a closed system
    """

    def __init__(self, order: List[str]):
        self.mic = MIC(order)
        self.icm = ICM(order)
        self.nspm = NSPM()

    def step(self, state: str, t: int) -> StepRecord:
        """
        Execute one coupled step.
        
        Returns a record showing:
        - MIC evolution
        - ICM inversion at depth=1 and depth=2
        - NSPM equivalence (always True)
        """
        mic_next = self.mic.next(state)
        icm_d1 = self.icm.compose(state, 1)
        icm_d2 = self.icm.compose(state, 2)
        nspm_equiv = self.nspm.is_equivalent(state, mic_next)
        
        return StepRecord(
            t=t,
            state=state,
            mic_next=mic_next,
            icm_d1=icm_d1,
            icm_d2=icm_d2,
            nspm_equiv=nspm_equiv,
        )


# ============================================================
# Demo
# ============================================================

def main() -> None:
    coupled = CoupledModel(ORDER)
    
    print("=" * 70)
    print("CORE STRUCTURE DEMONSTRATION")
    print("=" * 70)
    print()
    print("Structure:")
    print("  【Selection Layer】 MIC + ICM")
    print("    - Differences exist, subject exists")
    print("    - MIC: forward progression (closes through circularity)")
    print("    - ICM: reversible inversion (closes at depth=2)")
    print()
    print("  【Non-Selection Layer】 NSPM")
    print("    - No differences, infinite possibility")
    print("    - Opposing force to selection")
    print("    - Prevents unbounded expansion")
    print()
    print("  【Interdependence】")
    print("    - Without NSPM: selection would expand infinitely")
    print("    - Without MIC/ICM: nothing would be determined")
    print("    - Together: closed system")
    print()
    print("=" * 70)
    print()
    
    # Demonstrate on a few states
    test_indices = [0, 17, 32, 63]
    
    for idx in test_indices:
        state = ORDER[idx]
        record = coupled.step(state, idx)
        
        print(f"State {idx:2d}: {record.state}")
        print(f"  MIC.next():           {record.mic_next}")
        print(f"  ICM.compose(d=1):     {record.icm_d1}")
        print(f"  ICM.compose(d=2):     {record.icm_d2}  ← returns to origin")
        print(f"  NSPM.is_equivalent(): {record.nspm_equiv}  ← boundary (always True)")
        print()
    
    print("=" * 70)
    print("Verification of Closure:")
    print("=" * 70)
    print()
    
    # MIC circularity
    state = ORDER[0]
    for _ in range(len(ORDER)):
        state = coupled.mic.next(state)
    print(f"MIC after {len(ORDER)} steps:")
    print(f"  Returns to origin: {state == ORDER[0]}")
    print()
    
    # ICM closure at depth=2
    all_close = all(
        coupled.icm.compose(s, 2) == s
        for s in ORDER
    )
    print(f"ICM closure at depth=2:")
    print(f"  All states return to origin: {all_close}")
    print()
    
    print("=" * 70)
    print("Core Insight:")
    print("=" * 70)
    print()
    print("  循環して閉じる (circular closure)")
    print("  その裏には非選択層がある (non-selection layer beneath)")
    print()
    print("  選択層 = 差分あり = 主体はあるけど一方通行")
    print("  非選択層 = 可能性∞ = どこにでも座標はとりうる")
    print("  相互依存 = 両方あって初めて閉じる")
    print("=" * 70)


if __name__ == "__main__":
    main()
