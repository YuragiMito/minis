"""
MIC v5 Unit Tests

Tests for core MIC v5 implementation.
"""

import pytest
import sys
from pathlib import Path

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from core.mic_model import MICv5, hamming, verify_pattern


class TestHamming:
    """Test Hamming distance calculation."""
    
    def test_identical(self):
        assert hamming('000', '000') == 0
        assert hamming('111', '111') == 0
    
    def test_single_bit(self):
        assert hamming('000', '001') == 1
        assert hamming('000', '100') == 1
    
    def test_all_bits(self):
        assert hamming('000', '111') == 3
        assert hamming('0000', '1111') == 4


class TestMICv5Basic:
    """Basic functionality tests."""
    
    def test_initialization(self):
        mic = MICv5(6, 'k3')
        assert mic.n_bits == 6
        assert mic.pattern_type == 'k3'
    
    def test_auto_type_selection(self):
        mic6 = MICv5(6, 'auto')
        assert mic6.pattern_type == 'k3'
        
        mic4 = MICv5(4, 'auto')
        assert mic4.pattern_type == 'k2'


class TestGeneration:
    """Test pattern generation."""
    
    def test_generate_6bit(self):
        mic = MICv5(6, 'k3')
        order = mic.generate()
        
        assert len(order) == 64
        assert len(set(order)) == 64  # All unique
        assert all(len(s) == 6 for s in order)
    
    def test_generate_9bit(self):
        mic = MICv5(9, 'k3')
        order = mic.generate()
        
        assert len(order) == 512
        assert len(set(order)) == 512


class TestVerification:
    """Test verification functionality."""
    
    def test_verify_6bit(self):
        mic = MICv5(6, 'k3')
        mic.generate()
        stats = mic.verify()
        
        assert stats['complete'] == True
        assert stats['states'] == 64
        assert stats['unique'] == 64
        assert set(stats['distance_set']).issubset({1, 3})
    
    def test_verify_closure(self):
        mic = MICv5(6, 'k3')
        mic.generate()
        stats = mic.verify()
        
        # Closure distance should be in allowed set
        assert stats['closure'] in {1, 3}


class TestDataFiles:
    """Test loading from data files."""
    
    @pytest.mark.parametrize("filename,n_bits,expected_states", [
        ("mic_2bit_v5.txt", 2, 4),
        ("mic_3bit_v5.txt", 3, 8),
        ("mic_6bit_v5.txt", 6, 64),
    ])
    def test_load_file(self, filename, n_bits, expected_states):
        data_dir = Path(__file__).parent.parent / 'data'
        filepath = data_dir / filename
        
        if not filepath.exists():
            pytest.skip(f"Data file not found: {filepath}")
        
        mic = MICv5.load_from_file(str(filepath))
        assert len(mic.order) == expected_states
        assert mic.n_bits == n_bits


if __name__ == '__main__':
    pytest.main([__file__, '-v'])
