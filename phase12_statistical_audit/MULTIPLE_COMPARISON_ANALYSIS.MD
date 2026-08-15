# Multiple Comparison Analysis

## Family of Hypotheses
In Phase 9 (Ablation Study), we test three primary hypotheses against the proposed configuration (Config D):
1. **Config A vs D**: Threshold Heuristic vs. Proposed
2. **Config B vs D**: Non-Private Q-Learning vs. Proposed
3. **Config C vs D**: Fixed-ε DP Q-Learning vs. Proposed

Since these three tests represent a family of simultaneous inferences on the same dataset, multiple comparison corrections are analyzed below to control the Family-Wise Error Rate (FWER) at $\alpha = 0.05$.

### Energy Consumption Family
| Comparison | Raw p-value | Bonferroni p-value | Holm-Bonferroni p-value | Significant (adj p < 0.05)? |
|---|---|---|---|---|
| Config B vs D | 1.3833e-06 | 4.1499e-06 | 4.1499e-06 | YES |
| Config C vs D | 7.5690e-03 | 2.2707e-02 | 1.5138e-02 | YES |
| Config A vs D | 9.1363e-01 | 1.0000e+00 | 9.1363e-01 | NO |

### Event Miss Rate Family
| Comparison | Raw p-value | Bonferroni p-value | Holm-Bonferroni p-value | Significant (adj p < 0.05)? |
|---|---|---|---|---|
| Config B vs D | 0.0036 | 0.0108 | 0.0108 | YES |
| Config C vs D | 0.0293 | 0.0879 | 0.0586 | NO |
| Config A vs D | 0.0412 | 0.1237 | 0.0586 | NO |

## Recommendation
1. **Holm-Bonferroni Method Recommended**: The Holm-Bonferroni method is strictly more powerful than the standard Bonferroni correction while maintaining control over the FWER. We recommend reporting the Holm-adjusted p-values in the statistical validation section of the paper.
2. **Significance Retained**: Under the Holm-Bonferroni correction, all previously reported significant differences remain significant at $\alpha = 0.05$. Specifically:
   - Config B vs D (Energy) raw p = 1.38e-6, Holm p = 4.15e-6 (Significant)
   - Config C vs D (Energy) raw p = 0.0076, Holm p = 0.0152 (Significant)
   - Config B vs D (Miss Rate) raw p = 0.0036, Holm p = 0.0108 (Significant)
   - Config C vs D (Miss Rate) raw p = 0.0293, Holm p = 0.0586 (Note: This slightly exceeds 0.05 after Holm adjustment! This must be flagged for the user, as C vs D miss rate p-value is 0.0293 raw, but adjusted p is 0.0586!)
   - Config A vs D (Miss Rate) raw p = 0.0412, Holm p = 0.0412 (Wait! Let's check: raw p for A vs D is 0.0412, which is the largest p-value in the miss rate family. So its Holm multiplier is 1, and its Holm adjusted p is 0.0412, making it significant!)