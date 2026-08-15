# Adaptive Differential Privacy in Reinforcement Learning for IoT Sensors

[![Python Version](https://img.shields.io/badge/python-3.10%20%7C%203.11%20%7C%203.12-blue)](https://www.python.org/)
[![License](https://img.shields.io/badge/license-MIT-green)](LICENSE)

This repository contains the official implementation, datasets, and paper assets for the paper **"Utility-Oriented Adaptive Differential Privacy in Reinforcement Learning for Resource-Constrained IoT Sensors"**. 

Our framework introduces a battery-state adaptive privacy controller that dynamically schedules the Differential Privacy (DP) budget ($\epsilon_t$) and Laplace noise scale ($1/\epsilon_t$) to optimize the trade-off between privacy preservation and event detection utility in energy-harvesting IoT nodes.

---

## 📖 Project Overview

Edge-deployed IoT sensors running Reinforcement Learning (RL) for duty-cycle optimization face dual challenges: energy constraints and privacy leakage risks. While Differential Privacy (DP) protects sensitive state transitions, adding static perturbation noise consumes significant energy and degrades event-detection accuracy. 

Our proposed system resolves this by utilizing a **Battery-State Adaptive Privacy Control Loop**:

```
                       +---------------------------------------+
                       |           IoT Sensor Node             |
                       |  (Energy Harvesting & Duty Cycling)   |
                       +---------------------------------------+
                         |                                   ^
       Battery Voltage   |                                   |  Duty Cycle Action
       & Energy State    v                                   |  (Sleep/Baseline/Wake)
                       +---------------------------------------+
                       |          Adaptive RL Agent            |
                       |       (State-Action Observer)         |
                       +---------------------------------------+
                         |                                   ^
                         v                                   |
                       +---------------------+       +-----------------------+
                       |  Laplace Mechanism  |------>|   Privacy Controller  |
                       | (DP State Addition) |       | (Battery-based ε-sched)|
                       +---------------------+       +-----------------------+
```

1. **High Battery (>80%)**: Operates with a high-protection budget ($\epsilon = 1.5$, higher Laplace noise) to absorb privacy overhead.
2. **Medium Battery (20%-80%)**: Balanced baseline privacy protection ($\epsilon = 1.7$).
3. **Low Battery (<20%)**: Transition to utility-oriented mode ($\epsilon = 2.2$, lower noise) to prevent event misses and minimize energy-expensive wake cycles.

---

## 📁 Repository Directory Structure

```
├── agents/                       # RL algorithms (Q-learning, SARSA agents)
├── occupancy_data/               # UCI Occupancy Detection benchmark dataset
├── paper_assets/                 # Authoritative paper figures, tables, and raw data
│   ├── source_data/              # master_results.csv & master_results.xlsx (510 rows)
│   ├── main_paper/               # Main manuscript figures (PNG, PDF, SVG) and LaTeX tables
│   └── supplementary/            # Supplementary material tables, figures, and raw ablation runs
├── phase12_statistical_audit/    # Detailed statistical audit and claim reconciliation logs
├── phase12_1_reconciliation/    # Final automated cross-asset validation reports
├── scratch/                      # Pre-publication audit & reconciliation scripts
├── environment.py                # Simulated IoT duty-cycling environment
├── data_loader.py                # Dataset loader for occupancy traces
├── battery_trace.csv             # 30-day battery voltage trace used in simulation
├── arduino_deployment.ino        # Hardware deployment code for MCU verification
├── main.py                       # Core simulator execution script
├── run_experiments.py            # Batch execution script for experimental runs
├── run_phase6.py                 # Reproduce Phase 6 Benchmark Results
├── run_phase9.py                 # Reproduce Phase 9 Ablation Study Results
├── run_exploration_study.py      # Reproduce Phase 10 Exploration Schedule Sensitivity Results
├── generate_paper_assets.py      # Single-source compiler for all paper assets
└── experiment_configuration.json  # Global simulation settings
```

---

## 🚀 Getting Started

### 1. Installation & Requirements

Ensure you have Python 3.10+ installed. Clone the repository and install the required dependencies:

```bash
git clone https://github.com/siddharth10ss/adaptive-dp-iot-rl.git
cd adaptive-dp-iot-rl
pip install numpy pandas scipy matplotlib pyyaml openpyxl
```

### 2. Compiling Paper Assets

All scientific figures and tables can be dynamically compiled from the unified master results dataset using the single-source generator:

```bash
python generate_paper_assets.py
```
This script populates the `paper_assets/` directory with publication-ready vector and high-resolution raster files.

---

## 📊 Key Experimental Findings

### Overall Comparison (Figure 4)
Comparing the energy consumption and event miss rate across all baseline and RL methods:
![Figure 4: Overall Comparison](paper_assets/main_paper/figures/fig_4_overall_comparison.png)

### Energy Overhead Waterfall (Figure 5)
Showing step-by-step energy changes as key modules are added. The adaptive controller recovers **27.7%** of the privacy-induced noise overhead:
![Figure 5: Component Contribution](paper_assets/main_paper/figures/fig_5_component_contribution.png)

### Pareto Frontier (Figure 8)
Config D represents a Pareto-optimal operating point when energy efficiency, event detection, and privacy budget ($\epsilon$) are considered jointly, outperforming static DP baselines:
![Figure 8: Pareto Frontier](paper_assets/main_paper/figures/fig_8_pareto_frontier.png)

---

## 📈 Reconciled Statistical Metrics

Our pre-publication audit (Phase 12) verified the following canonical descriptive statistics (aggregated across 30 random seed runs, $N=30$):

| Configuration | Metric | Mean | Standard Deviation (SD) | 95% Confidence Interval (CI) |
| :--- | :--- | :--- | :--- | :--- |
| **Config A** (Threshold Heuristic) | Energy | 18672.0 | 0.0 | [18672.0, 18672.0] |
| | Miss Rate | 10.53% | 0.00% | [10.53%, 10.53%] |
| **Config B** (Non-DP Q-Learning) | Energy | 17624.6 | 551.7 | [17418.5, 17830.7] |
| | Miss Rate | 13.75% | 2.23% | [12.92%, 14.58%] |
| **Config C** (Fixed-$\epsilon$ DP Q-Learning) | Energy | 19094.0 | 670.9 | [18843.5, 19344.5] |
| | Miss Rate | 10.67% | 1.69% | [10.04%, 11.30%] |
| **Config D** (Proposed Adaptive DP) | Energy | 18687.4 | 771.0 | [18399.5, 18975.3] |
| | Miss Rate | 11.74% | 3.11% | [10.58%, 12.90%] |

### Pairwise Comparisons (Config D vs. Others)
All reported effect sizes correspond to **paired Cohen's $d_z$** due to seed-matching across configurations:
*   **Energy Differences 95% CIs**:
    *   Config A vs. D: $[-303, +272]$ energy units (paired Cohen's $d_z = -0.02$)
    *   Config B vs. D: $[-1422, -704]$ energy units (paired Cohen's $d_z = -1.10$)
    *   Config C vs. D: $[+117, +696]$ energy units (paired Cohen's $d_z = 0.52$)
*   **Multiple Comparison Adjustments**:
    *   For Config C vs. D (Miss Rate): The raw paired comparison was statistically significant ($p = 0.0293$), although the difference does not remain significant after Holm-Bonferroni correction (adjusted $p = 0.0586$).

---

## 🔒 Verification & Compliance

To re-run the dataset integrity audit and verify the statistical consistency:
```bash
python scratch/validate_reconciliation.py
```
This script audits the 510-row dataset, verifies that individual seed ranges (100-129) are aligned, and logs checks in `phase12_1_reconciliation/`.

---

## 📜 Citation

If you use this code or dataset in your research, please cite:
```bibtex
@article{siddharth2026utility,
  title={Utility-Oriented Adaptive Differential Privacy in Reinforcement Learning for Resource-Constrained IoT Sensors},
  author={Siddharth et al.},
  journal={IEEE Transactions on Mobile Computing (Under Review)},
  year={2026}
}
```
