# Single Source of Truth Claim Audit

## Audit of `master_results.csv` against Table and Figure Requirements

We inspected the current master schema of `master_results.csv` to verify whether it contains every metric used in the paper's figures and tables.

### Master Dataset Schema:
- Columns present: `['phase', 'config_id', 'method', 'seed', 'energy', 'miss_rate', 'battery_remaining', 'avg_sleep_interval', 'avg_eps_greedy', 'conv_episode', 'sram', 'flash', 'latency']`

---

## 1. Metric Audit Summary

| Metric | Present in `master_results.csv`? | Plotted/Reported in Figures/Tables? | Verification |
|---|---|---|---|
| **Energy** | Yes | Yes (Figs 4, 5, 8, Supp Fig S1; Tables III, IV, V, VI) | Verified |
| **Miss Rate** | Yes | Yes (Figs 4, 8; Tables III, IV, V, VI) | Verified |
| **Battery Remaining** | Yes | Yes (Supp Fig S1; Tables III, V) | Verified |
| **Sleep Interval** | Yes | Yes (Supp Fig S3; Tables III, V, VI) | Verified |
| **Convergence Episode** | Yes | Yes (Fig 6; Table VI) | Verified |
| **Exploration Probability** | Yes | Yes (Fig 6; Table VI) | Verified |
| **SRAM** | Yes | Yes (Table III) | Verified |
| **Flash** | Yes | Yes (Table III) | Verified |
| **Latency** | Yes | Yes (Table III) | Verified |
| **Action Percentages** | **NO** | Yes (Supp Fig S2) | **Absent** |
| **Epsilon (Budget)** | **NO** | Yes (Fig 7, Supp Fig S4; Table VII) | **Absent** |
| **Noise Magnitude (σ)** | **NO** | Yes (Supp Fig S4) | **Absent** |

---

## 2. Inconsistencies Found
1. **Action Percentages (`pct_a0`, `pct_a1`, `pct_a2`)**: Plotted in **Supplementary Figure S2 (Action Distribution)**, but completely missing from `master_results.csv`.
2. **Epsilon (`mean_epsilon`)**: Plotted in **Supplementary Figure S4 (Privacy Metrics)** and reported in **Table III & Table VII**, but missing from `master_results.csv` (the `avg_eps_greedy` column represents Q-learning exploration epsilon, not DP privacy budget epsilon).
3. **Noise Magnitude (`mean_noise_std`)**: Plotted in **Supplementary Figure S4**, but missing from `master_results.csv`.

## 3. Dependency Impact
- **Supplementary Figure S2 (Action Distribution)** depends on raw action percentages. In the code, it uses hardcoded approximations (`[55, 60, 50, 58]`, etc.) rather than reading them from the master dataset.
- **Supplementary Figure S4 (Privacy Metrics)** depends on raw `mean_epsilon` and `mean_noise_std`. In the code, it uses hardcoded values (`[1.5, 1.692]` and `[0.943, 0.843]`) instead of dynamically loading them.

## 4. Rationale & Recommendations
The current "single source of truth" claim is **technically inaccurate** because several plotted and reported metrics (action percentages, epsilon budgets, noise sigmas) are not present in the master results dataset.

### Recommended Solution:
To make the dataset a true single source of truth, **we should enrich `master_results.csv` and `master_results.xlsx`** to include these five missing columns:
- `pct_a0`, `pct_a1`, `pct_a2` (action distribution percentages)
- `mean_epsilon` (average privacy budget)
- `mean_noise_std` (average noise standard deviation)

This will allow `generate_paper_assets.py` to dynamically load and plot all figures and tables without any hardcoding, fulfilling the "single source of truth" standard.
