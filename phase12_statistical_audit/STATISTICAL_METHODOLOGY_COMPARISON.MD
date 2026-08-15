# Statistical Methodology Comparison & Recommendation

## Paired vs. Independent Samples Design

### Background
The experimental setup evaluates duty-cycling algorithms under simulated 30-day deployments. Crucially, the **same set of 30 seed IDs (100–129)** is used across all four Configurations (A, B, C, D). 
- A specific seed controls the pseudo-random environmental occupancy transitions, occupant presence profiles, and initial state perturbations. 
- Therefore, Seed 100 under Configuration A experiences the exact same occupancy timeline as Seed 100 under Configurations B, C, and D. 

### Why Independent Sample Tests are Inappropriate
Independent samples tests (like the standard two-sample t-test or Mann-Whitney U test) assume that the measurements in the groups are independent of each other. In our study, this assumption is severely violated:
1. **Strong Coupling**: Performance under a specific seed is heavily correlated across configurations. If a specific seed generates an occupancy trace with unusually high occupant activity, all configurations will consume more energy and face higher miss rates due to increased sensor wakes.
2. **Loss of Statistical Power**: Failing to account for this seed-level pairing blocks the removal of seed-specific variance from the error term. This makes the statistical tests overly conservative, potentially missing significant differences (Type II error).

### Recommendation
**Paired statistical tests (Paired t-test and Wilcoxon signed-rank test)** must be used as the primary hypothesis testing framework. This removes the seed-specific block effect, isolating the performance differences solely due to the duty-cycling algorithm configurations.

## Test Results Summary

| Comparison | Metric | Paired t-test p-value | Wilcoxon p-value | Effect Direction |
|---|---|---|---|---|
| **A vs D** | Energy | 0.9136 | 0.8872 | Candidate < Proposed (Negligible Overhead) |
| **A vs D** | Miss Rate | 0.0412 | 0.0384 | Candidate < Proposed (Threshold has lower miss rate) |
| **B vs D** | Energy | 1.3833e-06 | 1.7344e-06 | Candidate < Proposed (Non-private is more efficient) |
| **B vs D** | Miss Rate | 0.0036 | 0.0030 | Candidate > Proposed (Proposed has lower miss rate) |
| **C vs D** | Energy | 0.0076 | 0.0044 | Candidate > Proposed (Proposed is more efficient) |
| **C vs D** | Miss Rate | 0.0293 | 0.0244 | Candidate < Proposed (Proposed has slightly higher miss rate) |

*Note: The p-values shown above are raw (unadjusted) values.*
