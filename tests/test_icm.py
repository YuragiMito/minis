# test_icm.py
#
# Tests for ICM (Inversion-Closure Model)
# Purpose: verify composition axioms, not interpret meaning.

import pytest
from core.icm_model import ICM


def test_depth_zero_is_identity():
    """depth=0 returns the original state"""
    order = ["a", "b", "c", "d"]
    icm = ICM(order)

    for s in order:
        assert icm.compose(s, depth=0) == s


def test_closure_holds():
    """
    ICM's defining property:
    depth=2 must return to the original state (closure).
    """
    order = ["a", "b", "c", "d"]  # even length
    icm = ICM(order)

    for s in order:
        assert icm.compose(s, depth=2) == s


def test_invert_once_half_cycle():
    """invert_once performs half-cycle reflection"""
    order = ["a", "b", "c", "d"]  # N=4
    icm = ICM(order)

    assert icm.invert_once("a") == "c"
    assert icm.invert_once("b") == "d"
    assert icm.invert_once("c") == "a"
    assert icm.invert_once("d") == "b"


def test_composition_is_deterministic():
    """composition is deterministic"""
    order = ["a", "b", "c", "d"]
    icm = ICM(order)

    for s in order:
        assert icm.compose(s, 1) == icm.compose(s, 1)
        assert icm.compose(s, 2) == icm.compose(s, 2)


def test_closure_with_64_states():
    """closure holds for the actual 64-state ORDER"""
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

    icm = ICM(ORDER)

    for s in ORDER:
        assert icm.compose(s, depth=2) == s


def test_negative_depth_not_allowed():
    order = ["a", "b", "c", "d"]
    icm = ICM(order)

    with pytest.raises(ValueError):
        icm.compose("a", depth=-1)


def test_unknown_state_raises():
    order = ["a", "b", "c", "d"]
    icm = ICM(order)

    with pytest.raises(KeyError):
        icm.compose("x", depth=1)


def test_duplicate_states_not_allowed():
    with pytest.raises(ValueError):
        ICM(["a", "b", "a"])


def test_empty_order_not_allowed():
    with pytest.raises(ValueError):
        ICM([])


def test_even_length_required():
    """ICM requires even N for half-cycle inversion"""
    with pytest.raises(ValueError):
        ICM(["a", "b", "c"])  # odd length
