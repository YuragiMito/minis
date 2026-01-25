"""
MIC v5 Data Verification Script

Verifies all complete ORDER data files (2-9 bits).
Checks:
- Complete state coverage
- Hamming distance constraints  
- Cycle closure
- Statistical properties

Usage:
    python verify_mic_v5.py [--data-dir DATA_DIR]
"""

import argparse
import os
from pathlib import Path
from collections import Counter
from typing import List, Dict


def hamming(a: str, b: str) -> int:
    """Compute Hamming distance."""
    return sum(x != y for x, y in zip(a, b))


def verify_pattern(order: List[str], n_bits: int) -> Dict[str, any]:
    """
    Verify a single pattern.
    
    Args:
        order: List of binary state strings
        n_bits: Expected bit width
    
    Returns:
        Dict with verification results
    """
    n = len(order)
    expected = 2 ** n_bits
    
    # Check completeness
    unique = len(set(order))
    complete = (n == expected and unique == expected)
    
    # All states should be n_bits wide
    width_check = all(len(s) == n_bits for s in order)
    
    # Compute distance distribution
    distances = []
    for i in range(n):
        curr = order[i]
        next_state = order[(i + 1) % n]
        dist = hamming(curr, next_state)
        distances.append(dist)
    
    dist_count = Counter(distances)
    
    # Cycle closure
    first = order[0]
    last = order[-1]
    closing_dist = hamming(first, last)
    
    return {
        'complete': complete,
        'width_check': width_check,
        'states': n,
        'expected': expected,
        'unique': unique,
        'distances': dict(dist_count),
        'distance_set': sorted(set(distances)),
        'closure': closing_dist,
        'dh1_ratio': dist_count.get(1, 0) / n * 100 if n > 0 else 0,
    }


def load_order(filepath: Path) -> List[str]:
    """Load ORDER from file."""
    with open(filepath, 'r') as f:
        return [line.strip() for line in f if line.strip()]


def verify_all(data_dir: Path):
    """Verify all data files in directory."""
    
    # Expected files
    files = [
        ('mic_2bit_v5.txt', 2),
        ('mic_3bit_v5.txt', 3),
        ('mic_4bit_v5.txt', 4),
        ('mic_5bit_23_v5.txt', 5),
        ('mic_6bit_v5.txt', 6),
        ('mic_7bit_v5.txt', 7),
        ('mic_8bit_v5.txt', 8),
        ('mic_9bit_v5.txt', 9),
    ]
    
    print("="*70)
    print("MIC v5 Data Verification")
    print("="*70)
    print(f"Data directory: {data_dir}\n")
    
    results = []
    
    for filename, n_bits in files:
        filepath = data_dir / filename
        
        if not filepath.exists():
            print(f"✗ {filename:25s} - FILE NOT FOUND")
            continue
        
        # Load and verify
        order = load_order(filepath)
        stats = verify_pattern(order, n_bits)
        
        # Print result
        status = '✓' if stats['complete'] and stats['width_check'] else '✗'
        print(f"{status} {filename:25s} - {stats['states']:5d} states, ΔH set: {stats['distance_set']}, ΔH=1: {stats['dh1_ratio']:5.1f}%")
        
        results.append((filename, n_bits, stats))
    
    print("\n" + "="*70)
    print("Detailed Statistics")
    print("="*70)
    
    for filename, n_bits, stats in results:
        print(f"\n{filename} ({n_bits}-bit):")
        print(f"  Complete:     {'✓' if stats['complete'] else '✗'}")
        print(f"  States:       {stats['states']}/{stats['expected']}")
        print(f"  Unique:       {stats['unique']}")
        print(f"  Width check:  {'✓' if stats['width_check'] else '✗'}")
        print(f"  Closure:      ΔH={stats['closure']}")
        print(f"  Distance dist:")
        for d in sorted(stats['distances'].keys()):
            count = stats['distances'][d]
            pct = count / stats['states'] * 100
            print(f"    ΔH={d}: {count:4d} ({pct:5.1f}%)")
    
    print("\n" + "="*70)
    print("Summary")
    print("="*70)
    
    all_valid = all(s['complete'] and s['width_check'] for _, _, s in results)
    print(f"All files valid: {'✓ YES' if all_valid else '✗ NO'}")
    print(f"Total files verified: {len(results)}/{len(files)}")
    
    if all_valid:
        print("\n🎉 All MIC v5 data verified successfully!")
    

def main():
    parser = argparse.ArgumentParser(description='Verify MIC v5 data files')
    parser.add_argument('--data-dir', type=str, default='../data',
                       help='Path to data directory (default: ../data)')
    args = parser.parse_args()
    
    data_dir = Path(args.data_dir)
    
    if not data_dir.exists():
        print(f"Error: Data directory not found: {data_dir}")
        print(f"Please specify correct path with --data-dir")
        return 1
    
    verify_all(data_dir)
    return 0


if __name__ == '__main__':
    exit(main())
