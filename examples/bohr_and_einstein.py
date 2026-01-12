# Bohr and Einstein — Descriptive Complementarity and Deterministic Evolution
#
# Purpose:
# This implementation includes both Einstein's deterministic evolution
# and Bohr's context-dependent description.

from core.mic_model import MIC
from core.icm_model import ICM
from demos.einstein_model import EinsteinModel
from demos.bohr_context import BohrContext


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
    einstein = EinsteinModel(order=ORDER)
    bohr = BohrContext(mic=mic, icm=icm)

    state = ORDER[17]  # "101110"

    print("=" * 70)
    print("EINSTEIN AND BOHR: Two Perspectives on the Same State")
    print("=" * 70)
    print(f"\nInput state: {state}\n")

    # --- Einstein: deterministic evolution, observer-independent ---
    print("--- Einstein's Perspective (Deterministic, Observer-Independent) ---")
    e_measurement = einstein.measure(state)
    e_evolution = einstein.evolve(state)
    print("  Measurement (reads state):")
    print(f"    state: {e_measurement['state']}")
    print(f"    index: {e_measurement['index']}")
    print("  Evolution (deterministic):")
    print(f"    next state: {e_evolution}\n")
    print("  Einstein's principle:")
    print("    - State has observer-independent reality")
    print("    - Measurement reads, does not create")
    print("    - Evolution is deterministic and local\n")

    # --- Bohr: context-dependent description ---
    print("--- Bohr's Perspective (Context-Dependent Description) ---")
    b_mic_context = bohr.describe(state, context="MIC")
    b_icm_context = bohr.describe(state, context="ICM", depth=1)
    b_icm_closure = bohr.describe(state, context="ICM", depth=2)
    print("  MIC context:")
    print(f"    result: {b_mic_context['result']}")
    print("  ICM context (depth=1):")
    print(f"    result: {b_icm_context['result']}")
    print("  ICM context (depth=2, closure):")
    print(f"    result: {b_icm_closure['result']}\n")
    print("  Bohr's principle:")
    print("    - Description depends on observation context")
    print("    - Different contexts yield different results")
    print("    - State itself is unchanged (Einstein's point)\n")

    # --- Synthesis ---
    print("=" * 70)
    print("BOTH PERSPECTIVES IN THE SAME STRUCTURE")
    print("=" * 70)
    print("\nEinstein (State Layer):")
    print(f"  - State exists independently: {state}")
    print(f"  - State evolves deterministically: {state} → {e_evolution}\n")
    print("Bohr (Description Layer):")
    print(f"  - Same state, MIC description: {b_mic_context['result']}")
    print(f"  - Same state, ICM description: {b_icm_context['result']}")
    print("  - Description depends on context\n")
    print("Structure includes both:")
    print("  Einstein: state (observer-independent)")
    print("  Bohr:     description (context-dependent)")
    print("  Different layers, no contradiction")
    print("=" * 70)