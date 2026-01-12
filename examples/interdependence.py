# Interdependence — Selection Layer and Non-Selection Layer
#
# Purpose:
# Demonstrate the core structure of MINIS:
#   - Selection layer (MIC/ICM): differences exist, but closes
#   - Non-selection layer (NSPM): no differences, infinite possibility
#   - Together they form a closed system

from typing import List


class MIC:
    """Minimal Invariant Cycle - Forward progression"""
    
    def __init__(self, order: List[str]):
        self.order = list(order)
        self.N = len(order)
        self.index = {s: i for i, s in enumerate(order)}
    
    def next(self, state: str) -> str:
        return self.order[(self.index[state] + 1) % self.N]


class ICM:
    """Inversion-Closure Model - Reversible inversion"""
    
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


class NSPM:
    """Non-Selective Phase Model - Boundary of equivalence"""
    
    def is_equivalent(self, a, b) -> bool:
        """
        Unconditional equivalence declaration.
        Represents the non-selection layer:
        all states are structurally equivalent.
        """
        return True


if __name__ == "__main__":
    ORDER = [
        "111111","111110","111100","111101","111010","111011","111001","111000",
        "110000","110001","110011","110010","110101","110100","110110","110111",
        "101111","101110","101100","101101","101010","101011","101001","101000",
        "100000","100001","100011","100010","100101","100100","100110","100111",
        "000000","000001","000011","000010","000101","000100","000110","000111",
        "001111","001110","001100","001101","001010","001011","001001","001000",
        "010000","010001","010011","010010","010101","010100","010110","010111",
        "011111","011110","011100","011101","011010","011011","011001","011000"
    ]
    
    mic = MIC(ORDER)
    icm = ICM(ORDER)
    nspm = NSPM()
    
    print("=" * 70)
    print("INTERDEPENDENCE: Selection and Non-Selection Layers")
    print("=" * 70)
    print()
    
    state_a = ORDER[0]   # "111111"
    state_b = ORDER[32]  # "000000"
    
    print("Core structure of MINIS:")
    print()
    print("【Selection Layer】 MIC + ICM")
    print("  - Differences exist")
    print("  - Subjects exist")
    print("  - Forward motion (MIC)")
    print("  - But does not expand infinitely")
    print("  - Closes through:")
    print("    • MIC: circular return (64 steps → origin)")
    print("    • ICM: inversion closure (depth=2 → origin)")
    print()
    print("【Non-Selection Layer】 NSPM")
    print("  - No differences")
    print("  - Infinite possibility (any coordinate)")
    print("  - Acts as the opposing force to selection")
    print("  - Prevents unbounded expansion")
    print()
    
    print("=" * 70)
    print("Demonstration:")
    print("=" * 70)
    print()
    
    # Selection layer: differences exist
    print(f"Two states: {state_a} and {state_b}")
    print()
    print("In the selection layer (MIC/ICM):")
    print(f"  - These states are different: {state_a} ≠ {state_b}")
    print(f"  - MIC evolution:")
    print(f"      {state_a} → {mic.next(state_a)}")
    print(f"      {state_b} → {mic.next(state_b)}")
    print(f"  - ICM inversion:")
    print(f"      {state_a} at depth=1 → {icm.compose(state_a, 1)}")
    print(f"      {state_b} at depth=1 → {icm.compose(state_b, 1)}")
    print()
    print("  But both close:")
    print(f"    MIC: after 64 steps → returns to origin")
    print(f"    ICM: after depth=2 → returns to origin")
    print()
    
    # Non-selection layer: no differences
    print("In the non-selection layer (NSPM):")
    print(f"  - All states are equivalent:")
    print(f"      NSPM.is_equivalent({state_a}, {state_b}) = {nspm.is_equivalent(state_a, state_b)}")
    print(f"      NSPM.is_equivalent(anything, anything) = True")
    print()
    
    print("=" * 70)
    print("INTERPRETATION:")
    print("=" * 70)
    print()
    print("The system requires BOTH layers:")
    print()
    print("  Without NSPM (non-selection):")
    print("    → Selection would expand indefinitely")
    print("    → MIC would spiral outward")
    print("    → ICM would create infinite distinctions")
    print()
    print("  Without MIC/ICM (selection):")
    print("    → Nothing would be determined")
    print("    → No subject, no progression")
    print("    → Pure undifferentiated possibility")
    print()
    print("  With BOTH:")
    print("    → Selection provides subject and motion")
    print("    → Non-selection provides opposing force")
    print("    → Together they form a CLOSED system")
    print()
    print("This is the core structure:")
    print("  循環して閉じる (circular closure)")
    print("  その裏には非選択層がある (non-selection layer beneath)")
    print()
    print("  選択層 = 差分あり = 主体はあるけど一方通行")
    print("  非選択層 = 可能性∞ = どこにでも座標はとりうる")
    print("  相互依存 = 両方あって初めて閉じる")
    print("=" * 70)
