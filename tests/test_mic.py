# test_mic.py
#
# Tests for MIC (Minimal Invariant Cycle Model)
# Purpose: verify axioms, not demonstrate behavior.

import pytest
from core.mic_model import MIC


def test_cycle_returns_to_origin():
    order = ["a", "b", "c", "d"]
    mic = MIC(order)

    s = order[0]
    for _ in range(len(order)):
        s = mic.next(s)

    assert s == order[0]


def test_prev_is_inverse_of_next():
    order = ["a", "b", "c", "d"]
    mic = MIC(order)

    for s in order:
        assert mic.prev(mic.next(s)) == s
        assert mic.next(mic.prev(s)) == s


def test_unknown_state_raises():
    order = ["a", "b", "c"]
    mic = MIC(order)

    with pytest.raises(KeyError):
        mic.next("x")


def test_duplicate_states_not_allowed():
    with pytest.raises(ValueError):
        MIC(["a", "b", "a"])


def test_empty_order_not_allowed():
    with pytest.raises(ValueError):
        MIC([])
