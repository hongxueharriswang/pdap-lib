"""Verify the corrected Clopper–Pearson certification procedure."""
from pdap import (certification_power, clopper_pearson_lower, critical_value,
                  sample_size_for_power)

p_min, alpha, N = 0.90, 0.05, 1000

k_star = critical_value(N, p_min, alpha)
print(f"Corrected critical value k*(N={N}) = {k_star}")
print(f"Lower bound at k*: {clopper_pearson_lower(k_star, N, alpha):.4f}")
print(f"Lower bound at N:  {clopper_pearson_lower(N, N, alpha):.4f}")
assert k_star is not None and k_star < N, "Critical value must be < N (bug)"
assert abs(clopper_pearson_lower(k_star, N, alpha) - p_min) < 0.005

N_req = sample_size_for_power(p_min=p_min, delta=0.02, alpha_conf=alpha, beta=0.10)
power = certification_power(N_req, p_min + 0.02, p_min, alpha)
print(f"Required N for power 0.90 at p_1 = {p_min + 0.02}: {N_req}")
print(f"Power at that N: {power:.4f}")
assert N_req > N, "Power-calibrated N should exceed N=1000"
print("OK: Clopper–Pearson critical value and power calibration verified.")
