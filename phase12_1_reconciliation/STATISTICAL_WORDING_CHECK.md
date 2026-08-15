# Statistical Wording Check

## Objective: Ensure statistical tests and effect sizes are precisely defined.

### 1. Table IV Column Names:
- **`Energy Cohen d`** was renamed to **`Energy Cohen dz`**.
- **`Miss Cohen d`** was renamed to **`Miss Cohen dz`**.
- This matches the paired Cohen's dz calculations exactly.

### 2. Table IV Caption:
- **Table IV caption** now explicitly reads: `"Statistical significance of energy and miss rate differences compared to Config D (Proposed). Effect sizes are reported as paired Cohen's dz, computed from the seed-matched differences."`
- This ensures absolute clarity that the effect size reported is $d_z$ (based on matched seeds) rather than independent pooled $d$.

### 3. Multiple Comparison Wording:
- For Config C vs D, raw paired p-value is **0.0293**, which is significant at $lpha = 0.05$ raw.
- After Holm correction, the adjusted p-value is **0.0586**, which is **no longer significant** at $lpha = 0.05$.
- Wording recommendation: *"The raw paired comparison was significant (p = 0.0293), although the difference did not remain significant after Holm-Bonferroni correction (adjusted p = 0.0586)."* This must be incorporated into the manuscript text.
