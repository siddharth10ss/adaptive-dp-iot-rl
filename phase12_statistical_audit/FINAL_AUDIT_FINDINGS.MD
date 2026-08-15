# Final Audit Findings

This document presents the reconciled statistical analysis and identifies critical, major, and minor issues within the manuscript and asset repository.

---

## 🔴 Critical Issues
*No critical issues found (there are no mathematical errors or fabricated data).*

---

## 🟠 Major Issues

### 1. Incomplete "Single Source of Truth" master results schema
- **Exact Location**: `paper_assets/source_data/master_results.csv` and `master_results.xlsx`
- **Current Value/Claim**: The manuscript and reports claim that all tables and figures are dynamically derived from a single unified master dataset.
- **Discrepancy**: The columns `pct_a0`, `pct_a1`, `pct_a2` (action selection percentages), `mean_epsilon` (privacy budget epsilon), and `mean_noise_std` (noise scale sigma) are completely absent from `master_results.csv`.
- **Reason for Discrepancy**: These columns were omitted during the compile step in `generate_paper_assets.py`.
- **Recommended Correction**: Enrich `master_results.csv` and `master_results.xlsx` to include these 5 columns from the raw Phase 9 ablation output. This makes the master dataset a complete, technically accurate single source of truth.
- **Regeneration Required**: Yes, requires rebuilding `master_results.csv` and updating `generate_paper_assets.py` to pull them dynamically.

---

## 🟡 Minor Issues

### 1. Qualification of "Pareto-Optimality" Claim
- **Exact Location**: Manuscript text (Section V. Results - Pareto Analysis)
- **Current Value/Claim**: Config D is claimed to be "Pareto-optimal" without further qualification.
- **Discrepancy**: In the two-objective space (Energy vs. Miss Rate), Config D is dominated by SARSA, Expected SARSA, and the Threshold Heuristic. It is only Pareto-optimal when privacy is added as a third objective.
- **Recommended Correction**: Qualify the claim: "Config D is Pareto-optimal when privacy is included as a primary objective..."
- **Regeneration Required**: No (text correction only).

### 2. Correction of row count documentation
- **Exact Location**: Some reports/documentation refer to 480 rows in the master dataset.
- **Current Value/Claim**: 480 rows
- **Recalculated Value**: 510 rows (due to adding the Proposed Q-Learning 30 seeds to Phase 6 benchmark).
- **Recommended Correction**: Update the master README and report text to state 510 rows.
- **Regeneration Required**: Yes (README only).

### 3. Missing 0% label for Fixed Schedule in Supplementary S1
- **Exact Location**: Supplementary Figure S1
- **Current Value/Claim**: Fixed Schedule bar is invisible.
- **Recommended Correction**: Explicitly annotate `0.0%` above the Fixed Schedule bar.
- **Regeneration Required**: Yes.

---

## 🟢 Verified

1. **Config A Energy**: Mean = 18672.0, SD = 0.0 (Verified)
2. **Config B Energy**: Mean = 17624.6, SD = 551.7 (Verified)
3. **Config C Energy**: Mean = 19094.0, SD = 670.9 (Verified)
4. **Config D Energy**: Mean = 18687.4, SD = 771.0 (Verified)
5. **Phase 9 CIs (Energy/Miss Rate differences)**: All matching Table IV exactly (Verified)
6. **Phase 9 Effect Sizes**: All matching Table IV exactly under paired Cohen's dz definition (Verified)
7. **Phase 10 Claim**: Schedules 4, 5, and 6 reduce miss rate with p < 0.001 (Verified)
8. **Adaptive Recovery**: Value of 27.7% is mathematically exact (Verified)
