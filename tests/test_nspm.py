# tests/test_nspm.py
#
# Tests for NSPM (Non-Selective Phase Model)
# Purpose:
#   Verify that NSPM acts as a boundary declaration:
#   all states are unconditionally equivalent.
#
# Important:
#   NSPM is NOT an equality detector.
#   Equality detection must use Python's == operator.
#   NSPM only declares non-selective equivalence.

import pytest
from core.nspm_model import NSPM


def test_is_equivalent_always_true():
    """
    NSPM's defining property:
    is_equivalent must always return True,
    regardless of inputs.
    """
    nspm = NSPM()

    assert nspm.is_equivalent("A", "A") is True
    assert nspm.is_equivalent("A", "B") is True
    assert nspm.is_equivalent(0, 1) is True
    assert nspm.is_equivalent(None, object()) is True


def test_equivalence_is_unconditional():
    """
    NSPM does not inspect or compare values.
    Different objects must still be equivalent.
    """
    nspm = NSPM()

    a = {"x": 1}
    b = {"y": 2}

    assert nspm.is_equivalent(a, b) is True


def test_nspm_is_not_a_detector():
    """
    NSPM must not perform equality detection.
    This test explicitly contrasts NSPM with Python ==.
    """
    nspm = NSPM()

    a = "state_A"
    b = "state_B"

    # Actual equality detection (Python)
    assert (a == b) is False

    # NSPM boundary declaration
    assert nspm.is_equivalent(a, b) is True


def test_repr_is_stable():
    """
    __repr__ should clearly indicate boundary semantics.
    """
    nspm = NSPM()
    r = repr(nspm)

    assert "NSPM" in r
    assert "equivalent" in r.lower()
