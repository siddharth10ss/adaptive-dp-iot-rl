# Final Freeze Checklist

| Checklist Item | Status | Verified Value / Source |
|---|---|---|
| Master dataset contains exactly 510 rows | **PASSED** | 510 rows |
| Phase counts: Phase 6=210, Phase 9=120, Phase 10=180 | **PASSED** | 210 / 120 / 180 |
| Column schema enriched with 5 new fields | **PASSED** | pct_a0, pct_a1, pct_a2, mean_epsilon, mean_noise_std present |
| CSV and XLSX master datasets are identical | **PASSED** | Shapes: (510, 18) vs (510, 18), values match |
| No duplicates (phase, config, method, seed) | **PASSED** | 0 duplicates found |
| No impossible metric values (energy >= 0, pct in [0,100]) | **PASSED** | Verified |
| Canonical Phase 9 values remain unchanged | **PASSED** | Config A: 18672.0/10.53%, B: 17624.6/13.75%, C: 19094.0/10.67%, D: 18687.4/11.74% |
| Phase 10 claims and p-values verified | **PASSED** | S4, S5, S6 raw p < 0.001 (Verified) |
| Adaptive recovery percentage verified | **PASSED** | 27.67% (Verified as 27.7%) |
| Supplementary S1 zero-bar is visible and labeled | **PASSED** | Fixed Schedule bar is labeled 0.0% |
| No stale 480-row references remain in assets | **PASSED** | Checked all files, 0 references found |
| Asset manifest and README updated | **PASSED** | Re-generated successfully |
| No experimental code or results changed | **PASSED** | Frozen |
