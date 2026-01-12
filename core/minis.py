# MIC–ICM–NSPM Interdependent System (MINIS)

# ===== Utilities =====
def hamming(a: str, b: str) -> int:
    return sum(x != y for x, y in zip(a, b))


# ===== MIC =====
class MIC:
    """
    Minimal Invariant Cycle Model
    Deterministic circular state transition.
    """

    def __init__(self, order):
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


# ===== ICM =====
class ICM:
    """
    Inversion Composition Model
    Description inversion over a circular order.
    """

    def __init__(self, order):
        if not order:
            raise ValueError("order must be non-empty")
        if len(set(order)) != len(order):
            raise ValueError("order must contain unique states")

        self.order = list(order)
        self.N = len(order)
        self.index = {s: i for i, s in enumerate(order)}

    def invert_once(self, state: str) -> str:
        """
        Single inversion: half-cycle reflection.
        """
        return self.order[(self.index[state] + self.N // 2) % self.N]

    def compose(self, state: str, depth: int) -> str:
        """
        Repeated inversion.
        depth=0 is identity.
        """
        if depth < 0:
            raise ValueError("depth must be >= 0")

        s = state
        for _ in range(depth):
            s = self.invert_once(s)
        return s


# ===== NSPM =====
class NSPM:
    """
    Non-Selective Phase Model (NSPM)

    Boundary condition:
    - All states are structurally equivalent.
    - No selection, no preference, no distinction.

    NSPM declares equivalence unconditionally.
    It does NOT detect equality.
    """

    def is_equivalent(self, a, b) -> bool:
        """
        NSPM boundary: unconditional equivalence.
        Always returns True regardless of a and b.
        """
        return True

    def __repr__(self):
        return "NSPM(boundary: all states equivalent)"


# ===== Smoke Test =====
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

    # MIC cycle check
    s = ORDER[0]
    for _ in range(len(ORDER)):
        s = mic.next(s)
    assert s == ORDER[0]

    # ICM closure check (ORDER依存)
    for s in ORDER:
        assert icm.compose(s, 2) == s

    # NSPM boundary check (unconditional equivalence)
    assert nspm.is_equivalent("A", "A")
    assert nspm.is_equivalent("A", "B")

    print("✓ MIC: circular transition")
    print("✓ ICM: inversion closure (order-dependent)")
    print("✓ NSPM: unconditional equivalence (boundary)")
