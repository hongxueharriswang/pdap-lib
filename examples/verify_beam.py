"""Verify beam search against exhaustive enumeration on K=2 instances."""
from pdap import verify_beam_against_exhaustive

result = verify_beam_against_exhaustive(n_instances=20, seed=0)
print(f"Match rate: {result['match_rate']:.4f}")
print(f"Mean gap:   {result['mean_gap']:.4f}")
assert result["match_rate"] >= 0.99, "Beam search failed to match exhaustive optimum"
print("OK: beam search matches exhaustive enumeration.")
