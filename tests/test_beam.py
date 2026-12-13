"""Tests for beam search Stage-1 verification."""
from pdap import verify_beam_against_exhaustive


def test_beam_matches_exhaustive_on_small_instances():
    result = verify_beam_against_exhaustive(n_instances=20, seed=0)
    assert result["match_rate"] >= 0.99
    assert result["mean_gap"] < 1e-6
