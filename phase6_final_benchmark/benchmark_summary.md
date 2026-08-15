# Final Benchmark Evaluation Summary

*Generated: 2026-08-03 21:20:34*

## Performance Table (30 Seeds)
| Method | Energy | 95% CI Energy | Miss Rate | Training Time | Latency |
| :--- | :---: | :---: | :---: | :---: | :---: |
| Fixed Schedule | 21600.0 | [nan, nan] | 19.51% | 0.00s | 0.00ms |
| Threshold Heuristic | 18672.0 | [nan, nan] | 10.53% | 0.00s | 0.00ms |
| SARSA | 18151.4 | [18033.2, 18269.6] | 10.10% | 5.28s | 0.00ms |
| Expected SARSA | 18402.0 | [18269.6, 18534.4] | 9.74% | 6.14s | 0.00ms |
| Q-Learning (Non-DP) | 18273.8 | [18117.0, 18430.6] | 10.54% | 7.92s | 0.01ms |
| Q-Learning (DP, Fixed ε=1.0) | 19813.0 | [19493.4, 20132.6] | 10.49% | 12.63s | 0.01ms |
| Proposed Adaptive DP Q-Learning | 20117.4 | [19842.0, 20392.8] | 10.43% | 15.99s | 0.01ms |