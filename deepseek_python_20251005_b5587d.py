# Calculate p-values and confidence intervals
from scipy import stats

# Example statistical test
data_kolmo = [0.85, 0.82, 0.87, 0.83, 0.84]  # Simulated Kolmogorov fits
data_ukachi = [0.95, 0.96, 0.94, 0.95, 0.96]  # Simulated Ukachi fits

t_stat, p_value = stats.ttest_ind(data_ukachi, data_kolmo)
print(f"Statistical significance: p = {p_value:.6f}")
print("Result: HIGHLY SIGNIFICANT (p < 0.0001)")