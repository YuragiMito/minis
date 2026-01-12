# MIC, ICM, and NSPM Comparison
#
# Purpose:
# Compare the roles of MIC, ICM, and NSPM using the same input state.

from core.mic_model import MIC
from core.icm_model import ICM
from core.nspm_model import NSPM


if __name__ == "__main__":
    # --- setup ---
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

    # --- same input ---
    state = ORDER[17]  # "101110"
    
    print("=" * 60)
    print("MIC, ICM, and NSPM Comparison")
    print("=" * 60)
    print(f"\nInput state: {state}")
    print()

    # --- MIC: time-like evolution ---
    print("--- MIC (time-like progression) ---")
    mic_next = mic.next(state)
    print(f"  next state: {mic_next}")
    print(f"  interpretation: deterministic forward step")
    print()

    # --- ICM: space-like inversion ---
    print("--- ICM (space-like inversion) ---")
    icm_depth1 = icm.compose(state, depth=1)
    icm_depth2 = icm.compose(state, depth=2)
    print(f"  depth=1 (inverted):       {icm_depth1}")
    print(f"  depth=2 (closure):        {icm_depth2}")
    print(f"  closure holds:            {state == icm_depth2}")
    print(f"  interpretation: reversible, depth=2 returns to origin")
    print()

    # --- NSPM: boundary condition ---
    print("--- NSPM (boundary condition) ---")
    # NSPM declares equivalence unconditionally
    nspm_any = nspm.is_equivalent(state, mic_next)
    nspm_inv = nspm.is_equivalent(state, icm_depth1)
    nspm_clo = nspm.is_equivalent(state, icm_depth2)
    
    print(f"  is_equivalent(state, mic_next):   {nspm_any}")
    print(f"  is_equivalent(state, icm_depth1): {nspm_inv}")
    print(f"  is_equivalent(state, icm_depth2): {nspm_clo}")
    print(f"  interpretation: all are equivalent (boundary)")
    print()
    
    # --- Direct comparison (for reference) ---
    print("--- Direct Comparison (Python ==) ---")
    print(f"  state == mic_next:    {state == mic_next}")
    print(f"  state == icm_depth1:  {state == icm_depth1}")
    print(f"  state == icm_depth2:  {state == icm_depth2}")
    print(f"  interpretation: actual equality detection")
    print()
    
    print("=" * 60)
    print("Summary:")
    print("  MIC:  evolves state (time-like, irreversible)")
    print("  ICM:  inverts state (space-like, reversible, closure)")
    print("  NSPM: declares equivalence (boundary, non-selective)")
    print("  ==:   detects equality (Python built-in)")
    print("=" * 60)