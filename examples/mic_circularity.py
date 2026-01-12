# MIC Circularity — Demonstrating the Circular Structure
#
# Purpose:
# Show that MIC forms a closed cycle.
# After 64 steps, the system returns to the starting state.

from typing import List


class MIC:
    """Minimal Invariant Cycle"""
    
    def __init__(self, order: List[str]):
        self.order = list(order)
        self.N = len(order)
        self.index = {s: i for i, s in enumerate(order)}
    
    def next(self, state: str) -> str:
        """Deterministic forward step."""
        return self.order[(self.index[state] + 1) % self.N]


if __name__ == "__main__":
    # 64-state ORDER
    # This structure was inspired by the I Ching hexagram arrangement.
    # MINIS uses only the structural pattern, not symbolic meaning.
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
    
    print("=" * 70)
    print("MIC CIRCULARITY DEMONSTRATION")
    print("=" * 70)
    print()
    print("Core concept:")
    print("  MIC represents forward progression.")
    print("  But it does not expand indefinitely.")
    print("  After 64 steps, it returns to the origin.")
    print()
    
    start_state = ORDER[0]
    state = start_state
    
    print(f"Starting state: {start_state}")
    print()
    print("Stepping forward...")
    print()
    
    # Show first few and last few steps
    for step in range(1, 65):
        state = mic.next(state)
        
        if step <= 5 or step >= 60 or step == 32:
            print(f"  Step {step:2d}: {state}")
    
    print()
    print(f"After 64 steps: {state}")
    print(f"  → Returns to origin: {state == start_state}")
    print()
    
    print("=" * 70)
    print("INTERPRETATION:")
    print("=" * 70)
    print()
    print("MIC represents deterministic progression.")
    print("It moves forward step by step.")
    print()
    print("But MIC does not expand infinitely:")
    print("  - The structure is circular")
    print("  - After N steps (here N=64), it closes")
    print("  - The system returns to its starting point")
    print()
    print("This circularity prevents unbounded growth.")
    print("Forward motion exists, but within a closed boundary.")
    print()
    print("Note on 64 states:")
    print("  The 64-state structure was inspired by examining")
    print("  the I Ching (易経) hexagram arrangement.")
    print("  MINIS uses only the structural pattern,")
    print("  not the symbolic or interpretive meaning.")
    print("=" * 70)
