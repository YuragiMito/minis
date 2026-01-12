# Closure Visualization — ICM Depth and Closure Behavior
#
# Purpose:
# Demonstrate that ICM exhibits closure at depth=2.
# Shows how repeated inversion does not expand indefinitely,
# but returns to the origin.

from typing import List


def hamming(a: str, b: str) -> int:
    """Hamming distance between two binary strings."""
    if len(a) != len(b):
        raise ValueError("Length mismatch")
    return sum(x != y for x, y in zip(a, b))


class ICM:
    """Inversion-Closure Model"""
    
    def __init__(self, order: List[str]):
        self.order = list(order)
        self.N = len(order)
        self.index = {s: i for i, s in enumerate(order)}
    
    def invert_once(self, state: str) -> str:
        """Single inversion: half-cycle reflection."""
        i = self.index[state]
        return self.order[(i + self.N // 2) % self.N]
    
    def compose(self, state: str, depth: int) -> str:
        """Compose depth inversions."""
        if depth < 0:
            raise ValueError("depth must be >= 0")
        s = state
        for _ in range(depth):
            s = self.invert_once(s)
        return s


if __name__ == "__main__":
    # 64-state ORDER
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
    
    icm = ICM(ORDER)
    
    print("=" * 70)
    print("ICM CLOSURE VISUALIZATION")
    print("=" * 70)
    print()
    print("Core concept:")
    print("  ICM does not expand indefinitely.")
    print("  Repeated inversion returns to the origin at depth=2.")
    print()
    
    # Test multiple states
    test_states = [ORDER[0], ORDER[17], ORDER[32], ORDER[50]]
    
    for state in test_states:
        print(f"Starting state: {state}")
        print(f"  depth=0 (identity):     {icm.compose(state, 0)}")
        print(f"  depth=1 (inverted):     {icm.compose(state, 1)}")
        print(f"  depth=2 (closure):      {icm.compose(state, 2)}")
        print(f"  depth=3 (same as d=1):  {icm.compose(state, 3)}")
        print(f"  depth=4 (same as d=2):  {icm.compose(state, 4)}")
        
        # Verify closure
        d0 = icm.compose(state, 0)
        d2 = icm.compose(state, 2)
        d4 = icm.compose(state, 4)
        
        closure_holds = (d0 == d2 == d4 == state)
        print(f"  → Closure holds: {closure_holds}")
        print()
    
    print("=" * 70)
    print("INTERPRETATION:")
    print("=" * 70)
    print()
    print("ICM represents re-description through inversion.")
    print("Unlike unbounded expansion, ICM closes at depth=2.")
    print()
    print("This closure is structural, not interpretive:")
    print("  - depth=0: no inversion (identity)")
    print("  - depth=1: single inversion (half-cycle)")
    print("  - depth=2: double inversion (returns to origin)")
    print("  - depth≥2: periodic repetition (no new states)")
    print()
    print("Key insight:")
    print("  Inversion does not create infinite distinctions.")
    print("  It collapses back to the origin.")
    print("=" * 70)
