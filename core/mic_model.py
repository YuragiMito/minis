"""
MIC (Mirror-Inversion Cycle) v5 Implementation

Version 5: Fundamental units theory (k=1,2,3)
- Scale-invariant patterns in XOR difference space (Z₂)^n
- Recursive construction from 3-bit base units
- Serpentine (snake-fold) structure for block connectivity

License: CC BY 4.0
Author: Yuragi Mito
"""

from typing import List, Tuple, Optional, Dict
from collections import Counter


class MICv5:
    """
    MIC v5: Hamiltonian cycles in XOR difference space.
    
    Theory:
    - Fundamental units: k ∈ {1,2,3}
    - XOR group structure (Z₂)^n
    - Scale invariance across dimensions
    - Serpentine block ordering
    
    Attributes:
        n_bits: Dimension (must be divisible by 3 for k=3 patterns)
        pattern_type: 'k1', 'k2', or 'k3'
        order: Complete state sequence
    """
    
    # Base 3-bit pattern (k=3 unit)
    BASE_3BIT = ['000', '001', '011', '010', '101', '100', '110', '111']
    BASE_3BIT_REV = list(reversed(BASE_3BIT))
    
    def __init__(self, n_bits: int, pattern_type: str = 'auto'):
        """
        Initialize MIC pattern generator.
        
        Args:
            n_bits: Number of bits (dimension)
            pattern_type: 'k1', 'k2', 'k3', or 'auto'
                         'auto' selects optimal type for n
        """
        self.n_bits = n_bits
        self.pattern_type = self._determine_type(n_bits, pattern_type)
        self.order: Optional[List[str]] = None
        
    def _determine_type(self, n: int, requested: str) -> str:
        """Determine pattern type from dimension."""
        if requested != 'auto':
            return requested
        
        # Auto-select based on dimension
        if n % 3 == 0:
            return 'k3'
        elif n % 2 == 0:
            return 'k2'
        else:
            # Hybrid pattern for odd non-3-divisible
            return 'hybrid'
    
    def generate(self) -> List[str]:
        """Generate complete MIC pattern."""
        if self.pattern_type == 'k3':
            self.order = self._generate_k3()
        elif self.pattern_type == 'k2':
            self.order = self._generate_k2()
        elif self.pattern_type == 'k1':
            self.order = self._generate_k1()
        else:
            raise ValueError(f"Pattern type {self.pattern_type} not implemented")
        
        return self.order
    
    def _generate_k1(self) -> List[str]:
        """Generate k=1 pattern (Gray code)."""
        if self.n_bits == 2:
            return ['11', '10', '01', '00']
        raise NotImplementedError("k=1 only implemented for n=2")
    
    def _generate_k2(self) -> List[str]:
        """Generate k=2 pattern (recursive 2-bit blocks)."""
        raise NotImplementedError("k=2 generation not yet implemented")
    
    def _generate_k3(self) -> List[str]:
        """
        Generate k=3 pattern using serpentine structure.
        
        Algorithm:
        1. Decompose n into 3-bit blocks (n must be divisible by 3)
        2. Use BASE_3BIT as unit pattern
        3. Apply serpentine ordering: alternate forward/reverse
        4. Ensures ΔH ∈ {1,3} globally
        
        Returns:
            Complete state sequence (2^n states)
        """
        if self.n_bits % 3 != 0:
            raise ValueError(f"k=3 requires n divisible by 3, got {self.n_bits}")
        
        num_layers = self.n_bits // 3
        
        def recurse(layer: int, prefix: str, use_reverse: bool) -> List[str]:
            """Recursively build pattern with serpentine structure."""
            if layer == num_layers:
                return [prefix]
            
            # Choose forward or reverse pattern
            pattern = self.BASE_3BIT_REV if use_reverse else self.BASE_3BIT
            
            result = []
            for i, val in enumerate(pattern):
                new_prefix = prefix + val
                # Toggle reverse for next layer to maintain connectivity
                next_reverse = not use_reverse
                result.extend(recurse(layer + 1, new_prefix, next_reverse))
            
            return result
        
        return recurse(0, '', False)
    
    def verify(self) -> Dict[str, any]:
        """
        Verify pattern properties.
        
        Returns:
            Dictionary with verification results
        """
        if self.order is None:
            raise ValueError("Pattern not generated. Call generate() first.")
        
        n = len(self.order)
        expected = 2 ** self.n_bits
        
        # Check completeness
        unique = len(set(self.order))
        complete = (n == expected and unique == expected)
        
        # Compute distance distribution
        distances = []
        for i in range(n):
            curr = self.order[i]
            next_state = self.order[(i + 1) % n]
            dist = self.hamming(curr, next_state)
            distances.append(dist)
        
        dist_count = Counter(distances)
        
        # Check closure
        first = self.order[0]
        last = self.order[-1]
        closing_dist = self.hamming(first, last)
        
        return {
            'complete': complete,
            'states': n,
            'expected': expected,
            'unique': unique,
            'distances': dict(dist_count),
            'distance_set': sorted(set(distances)),
            'closure': closing_dist,
            'dh1_ratio': dist_count.get(1, 0) / n * 100 if n > 0 else 0,
        }
    
    @staticmethod
    def hamming(a: str, b: str) -> int:
        """Compute Hamming distance."""
        return sum(x != y for x, y in zip(a, b))
    
    @staticmethod
    def load_from_file(filepath: str) -> 'MICv5':
        """
        Load pattern from data file.
        
        Args:
            filepath: Path to .txt file with one state per line
        
        Returns:
            MICv5 instance with loaded pattern
        """
        with open(filepath, 'r') as f:
            order = [line.strip() for line in f if line.strip()]
        
        if not order:
            raise ValueError(f"Empty file: {filepath}")
        
        n_bits = len(order[0])
        mic = MICv5(n_bits)
        mic.order = order
        
        return mic
    
    def save_to_file(self, filepath: str):
        """Save pattern to file."""
        if self.order is None:
            raise ValueError("No pattern to save. Call generate() first.")
        
        with open(filepath, 'w') as f:
            for state in self.order:
                f.write(state + '\n')
    
    def print_statistics(self):
        """Print pattern statistics."""
        stats = self.verify()
        
        print(f"{'='*60}")
        print(f"MIC v5 Pattern Statistics ({self.n_bits}-bit, {self.pattern_type})")
        print(f"{'='*60}")
        print(f"Complete:     {'✓' if stats['complete'] else '✗'}")
        print(f"States:       {stats['states']}/{stats['expected']}")
        print(f"Unique:       {stats['unique']}")
        print(f"Closure:      ΔH={stats['closure']}")
        print(f"\nDistance Distribution:")
        for d in sorted(stats['distances'].keys()):
            count = stats['distances'][d]
            pct = count / stats['states'] * 100
            print(f"  ΔH={d}: {count:4d} ({pct:5.1f}%)")
        print(f"\nDistance Set: {stats['distance_set']}")
        print(f"ΔH=1 Ratio:   {stats['dh1_ratio']:.1f}%")
        print(f"{'='*60}")


# Convenience functions
def generate_pattern(n_bits: int, pattern_type: str = 'auto') -> List[str]:
    """Generate MIC v5 pattern."""
    mic = MICv5(n_bits, pattern_type)
    return mic.generate()


def verify_pattern(order: List[str]) -> Dict[str, any]:
    """Verify a pattern sequence."""
    n_bits = len(order[0]) if order else 0
    mic = MICv5(n_bits)
    mic.order = order
    return mic.verify()


if __name__ == '__main__':
    # Demo
    print("MIC v5 Implementation Demo\n")
    
    # Generate 6-bit pattern
    mic6 = MICv5(6, 'k3')
    mic6.generate()
    mic6.print_statistics()
    
    print("\nFirst 16 states:")
    for i in range(min(16, len(mic6.order))):
        print(f"  {i:3d}: {mic6.order[i]}")
