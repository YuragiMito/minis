# NSPM Model — Non-Selective Phase Model

from __future__ import annotations

from dataclasses import dataclass
from typing import Any


@dataclass(slots=True)
class NSPM:
    """
    NSPM (Non-Selective Phase Model)
    
    The NON-SELECTION LAYER in MINIS.
    
    Core structure role:
      - Represents the boundary where all differences disappear
      - No differences exist
      - Infinite possibility (any coordinate possible)
      - Acts as OPPOSING FORCE to selection (MIC/ICM)
      - Prevents unbounded expansion of the selection layer
    
    Critical distinction:
      NSPM is NOT an equality detector.
      It is a BOUNDARY DECLARATION.
      
      - is_equivalent() always returns True
      - This is unconditional, not based on comparison
      - Represents the non-selective boundary condition
      - For actual equality detection, use Python's == operator
    
    Interdependence:
      - Without MIC/ICM (selection layer): nothing would be determined
      - With MIC/ICM: forms a closed system
      - Selection provides structure and motion
      - Non-selection provides opposing force that prevents expansion
      - Together: 循環して閉じる (circular closure)
    
    Structural meaning:
      【Selection Layer】 MIC + ICM
        - 差分あり (differences exist)
        - 主体はあるけど一方通行 (subject exists, one-way motion)
        
      【Non-Selection Layer】 NSPM
        - 可能性∞ (infinite possibility)
        - どこにでも座標はとりうる (any coordinate possible)
        
      【Interdependence】
        - 両方あって初めて閉じる (both needed to close)
    
    Design constraints:
      - Does not evolve state
      - Does not produce descriptions
      - Does not perform selection
      - No physical or metaphysical claims
    """

    def is_equivalent(self, a: Any, b: Any) -> bool:
        """
        Unconditional equivalence declaration.

        Always returns True regardless of a and b.
        This is a boundary declaration, not a detection result.

        Represents the non-selection layer where all states
        are structurally equivalent (no differences exist).
        
        For actual equality detection, use standard comparison (a == b).
        
        This unconditional equivalence acts as the opposing force
        that prevents the selection layer from expanding infinitely.
        """
        return True
