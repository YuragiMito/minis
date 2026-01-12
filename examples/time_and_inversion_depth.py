# Time and Inversion Depth — Deterministic Evolution and Descriptive Closure
#
# Purpose:
# Compare time-like evolution (MIC) with space-like inversion (ICM).
# Demonstrates:
#   - MIC: irreversible time progression
#   - ICM: reversible inversion with depth=2 closure
#   - NSPM: boundary condition (all equivalent)

from core.mic_model import MIC
from core.icm_model import ICM
from core.nspm_model import NSPM


if __name__ == "__main__":
    # --- ORDER (64-state cycle) ---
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

    # --- setup ---
    mic = MIC(ORDER)
    icm = ICM(ORDER)
    nspm = NSPM()

    state = ORDER[0]  # initial state

    print("=" * 70)
    print("TIME AND INVERSION DEPTH: Irreversibility and Closure")
    print("=" * 70)
    print()
    print("t | state(t) | depth=0        depth=1        depth=2        Equal?")
    print("--+----------+------------------------------------------------------")

    for t in range(6):
        # Descriptions at different inversion depths
        desc_depth_0 = state
        desc_depth_1 = icm.compose(state, depth=1)
        desc_depth_2 = icm.compose(state, depth=2)
        
        # Check closure
        closure = "✓" if desc_depth_0 == desc_depth_2 else "✗"
        
        print(
            f"{t} | {state} | "
            f"{desc_depth_0}  {desc_depth_1}  {desc_depth_2}  {closure}"
        )

        # Direct comparison (detection)
        if desc_depth_0 == desc_depth_2:
            print("   └─ Closure: depth=2 returns to origin")
            # NSPM boundary semantics (always True)
            nspm_equiv = nspm.is_equivalent(desc_depth_0, desc_depth_2)
            print(f"      NSPM boundary: all equivalent = {nspm_equiv}")

        # Time evolution (irreversible, independent of inversion)
        state = mic.next(state)

    print()
    print("=" * 70)
    print("Observations:")
    print("  TIME (MIC):      irreversible, moves forward (t → t+1)")
    print("  INVERSION (ICM): reversible, depth=2 returns to origin")
    print("  NSPM:            boundary condition (all states equivalent)")
    print()
    print("Structure includes:")
    print("  MIC and ICM operate on different axes:")
    print("    - MIC:  time-like (irreversible progression)")
    print("    - ICM:  space-like (reversible inversion)")
    print("    - NSPM: boundary (non-selective equivalence)")
    print("=" * 70)