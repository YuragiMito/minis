# MIC Model — Minimal Invariant Cycle

class MIC:
    """
    MIC (Minimal Invariant Cycle)
    
    Part of the SELECTION LAYER in MINIS.
    
    Core structure role:
      - Represents forward progression (one-way motion)
      - Differences exist between states
      - Subject exists (deterministic trajectory)
      - But does NOT expand infinitely
      - Closes through CIRCULARITY (returns to origin after N steps)
    
    Structural properties:
      - Invariant: the circular structure (ORDER) does not change
      - Irreversible: represents time-like forward progression
      - Deterministic: same state always produces same next state
      - Local: transitions depend only on current state
      - Observer-independent: evolution does not depend on observation
    
    Interdependence:
      - Without NSPM (non-selection layer): would expand infinitely
      - With NSPM: forms a closed system through opposing forces
    
    Design constraints:
      - No interpretation of state meaning
      - No physical or metaphysical claims
    """

    def __init__(self, order):
        if not order:
            raise ValueError("order must be non-empty")
        if len(set(order)) != len(order):
            raise ValueError("order must contain unique states")

        self.order = list(order)
        self.N = len(order)
        self.index = {s: i for i, s in enumerate(order)}

    def next(self, state):
        """
        Deterministic local transition to the next state.
        
        Represents forward, time-like progression in the selection layer.
        After N steps, returns to the starting state (circularity).
        
        This circularity prevents unbounded expansion.
        """
        if state not in self.index:
            raise KeyError(f"Unknown state: {state!r}")

        return self.order[(self.index[state] + 1) % self.N]

    def prev(self, state):
        """
        Transition to the previous state.

        Note:
        This does not imply time reversal.
        It is provided for structural analysis of the invariant cycle.
        The forward direction (next) represents the primary progression.
        """
        if state not in self.index:
            raise KeyError(f"Unknown state: {state!r}")

        return self.order[(self.index[state] - 1) % self.N]
