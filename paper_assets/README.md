# Manuscript Assets Directory

This folder contains all publication-ready figures, tables, LaTeX source code, and data sheets required to compile the manuscript. All metrics are derived from a single unified master dataset.

---

## Folder Structure

```
paper_assets/
├── source_data/
│   ├── master_results.csv                 ← Single source of truth for all results
│   ├── master_results.xlsx                ← Excel version of the master dataset
│   └── data_lineage.md                    ← Maps data rows to original phase CSVs
│
├── config/
│   └── publication_config.yaml            ← Visual design tokens (fonts, colors, sizes)
│
├── main_paper/
│   ├── figures/                           ← PDF, SVG, PNG (600 dpi) and captions
│   └── tables/                            ← CSV, Markdown, LaTeX (.tex) and captions
│
├── supplementary/
│   ├── figures/
│   └── tables/
│
├── asset_manifest.json                    ← Full metadata and lineage for all assets
└── README.md                              ← This documentation file
```

---

## Assets Manifest & Mapping

### Main Paper Figures
1. **Figure 1**: System Architecture Diagram
   - Filename: `main_paper/figures/fig1_system_architecture`
   - Source: Conceptual drawing code in `generate_paper_assets.py`
   - Suggested Placement: Section III. Methodology (System Model)
2. **Figure 2**: Controller Workflow Flowchart
   - Filename: `main_paper/figures/fig2_controller_workflow`
   - Source: Workflow code in `generate_paper_assets.py`
   - Suggested Placement: Section III. Methodology (Adaptive Privacy Controller)
3. **Figure 3**: Experimental Pipeline Diagram
   - Filename: `main_paper/figures/fig3_experimental_pipeline`
   - Source: Diagram code in `generate_paper_assets.py`
   - Suggested Placement: Section IV. Experimental Setup
4. **Figure 4**: Overall Performance Comparison
   - Filename: `main_paper/figures/fig4_overall_comparison`
   - Source: `master_results.csv` (aggregated)
   - Suggested Placement: Section V. Results & Discussion (Performance Summary)
5. **Figure 5**: Component Contribution (Ablation Waterfall)
   - Filename: `main_paper/figures/fig5_component_contribution`
   - Source: `master_results.csv` (ablation rows)
   - Suggested Placement: Section V. Results & Discussion (Ablation Study)
6. **Figure 6**: Exploration Schedule Comparison
   - Filename: `main_paper/figures/fig6_exploration_comparison`
   - Source: `master_results.csv` (exploration rows)
   - Suggested Placement: Section V. Results & Discussion (Exploration Study)
7. **Figure 7**: Adaptive Privacy Budget Schedule
   - Filename: `main_paper/figures/fig7_adaptive_epsilon_schedule`
   - Source: Rationale schedule mapping
   - Suggested Placement: Section III. Methodology (State Mapping)
8. **Figure 8**: Pareto Frontier (Energy vs. Miss Rate)
   - Filename: `main_paper/figures/fig8_pareto_frontier`
   - Source: `master_results.csv` (all methods)
   - Suggested Placement: Section V. Results & Discussion (Pareto Analysis)

### Main Paper Tables
- **Table I**: Reinforcement learning and environment parameters (`table1_rl_env_params`)
  - Suggested Placement: Section IV. Experimental Setup
- **Table II**: IoT environment parameters (`table2_experimental_parameters`)
  - Suggested Placement: Section IV. Experimental Setup
- **Table III**: Overall performance summary (`table3_overall_comparison`)
  - Suggested Placement: Section V. Results & Discussion (Performance Summary)
- **Table IV**: Comparative significance analysis (`table4_statistical_significance`)
  - Suggested Placement: Section V. Results & Discussion (Statistical Validity)
- **Table V**: Ablation isolated metrics (`table5_ablation_results`)
  - Suggested Placement: Section V. Results & Discussion (Ablation Study)
- **Table VI**: Exploration sensitivity statistics (`table6_exploration_results`)
  - Suggested Placement: Section V. Results & Discussion (Exploration Study)
- **Table VII**: Battery-adaptive budget mapping (`table7_adaptive_privacy_budget`)
  - Suggested Placement: Section III. Methodology (Adaptive DP)

---

## Reproducibility Metadata
- **Generation Date**: 2026-08-15 13:24:42
- **Python Version**: 3.12.10 (tags/v3.12.10:0cc8128, Apr  8 2025, 12:21:36) [MSC v.1943 64 bit (AMD64)]
- **Design Tokens**: Defined in `paper_assets/config/publication_config.yaml`
- **Git Commit Hash**: (Not in a Git repository or Git not initialized)
