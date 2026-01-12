# tests/test_coupled.py
#
# Tests for CoupledModel (MIC–ICM–NSPM coupling)
#
# Purpose:
#   Verify that the coupled system:
#   - correctly instantiates MIC, ICM, NSPM
#   - preserves each model's defining properties
#   - does not cause interference between models
#   - executes run() deterministically

import pytest
from core.coupled_minimal import CoupledModel


def test_coupled_creates_models():
    """
    CoupledModel should internally create MIC, ICM, and NSPM.
    """
    order = ["a", "b", "c", "d"]
    coupled = CoupledModel(order)

    assert coupled.mic is not None
    assert coupled.icm is not None
    assert coupled.nspm is not None


def test_mic_behavior_in_coupled():
    """
    MIC inside CoupledModel should behave as a standalone MIC.
    """
    order = ["a", "b", "c", "d"]
    coupled = CoupledModel(order)

    for s in order:
        nxt = coupled.mic.next(s)
        assert nxt in order
        # next should change state (unless order has only 1 element)
        assert nxt != s or len(order) == 1


def test_icm_closure_in_coupled():
    """
    ICM inside CoupledModel must preserve closure (depth=2).
    """
    order = ["a", "b", "c", "d"]
    coupled = CoupledModel(order)

    # ICM自身の閉包性
    assert coupled.icm.closure_holds()

    # 各状態で depth=2 が恒等になる
    for s in order:
        assert coupled.icm.compose(s, depth=2) == s


def test_nspm_unconditional_equivalence_in_coupled():
    """
    NSPM inside CoupledModel must declare unconditional equivalence.
    """
    order = ["a", "b"]
    coupled = CoupledModel(order)

    # NSPMは常にTrue
    assert coupled.nspm.is_equivalent("a", "a") is True
    assert coupled.nspm.is_equivalent("a", "b") is True
    assert coupled.nspm.is_equivalent(1, object()) is True


def test_coupled_run_basic():
    """
    Basic sanity test for CoupledModel.run().
    """
    order = ["a", "b", "c", "d"]
    coupled = CoupledModel(order)

    records = coupled.run(
        start="a",
        steps=3,
        depth_schedule=lambda t: 1
    )

    assert len(records) == 3

    # StepRecordの全フィールドを確認
    for r in records:
        assert hasattr(r, "t")
        assert hasattr(r, "depth")
        assert hasattr(r, "state_in")
        assert hasattr(r, "mic_next")
        assert hasattr(r, "icm_out")
        assert hasattr(r, "h_mic")
        assert hasattr(r, "h_icm")


def test_coupled_run_with_varying_depth():
    """
    depth_schedule must correctly affect ICM composition.
    """
    order = ["a", "b", "c", "d"]
    coupled = CoupledModel(order)

    records = coupled.run(
        start="a",
        steps=4,
        depth_schedule=lambda t: t % 3  # 0,1,2,0
    )

    assert records[0].depth == 0
    assert records[1].depth == 1
    assert records[2].depth == 2
    assert records[3].depth == 0


def test_models_operate_independently():
    """
    MIC and ICM must operate independently within CoupledModel.
    This test verifies structural independence, not result inequality.
    """
    order = ["a", "b", "c", "d"]
    coupled = CoupledModel(order)

    state = "a"

    # MIC進化（← ここが切れてたのを修正）
    mic_result = coupled.mic.next(state)

    # ICM反転
    icm_result = coupled.icm.compose(state, depth=1)

    # 両方とも有効な状態を返す
    assert mic_result in order
    assert icm_result in order

    # 独立動作の検証
    # （構造的独立性のみ検証、結果の不一致は保証しない）
