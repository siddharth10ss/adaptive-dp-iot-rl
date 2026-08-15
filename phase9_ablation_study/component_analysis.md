# Component Contribution Analysis

## Incremental Contribution Table

| Step | Added Component | Energy (Mean) | Miss Rate | Battery Remaining | Main Benefit |
| :--- | :--- | :---: | :---: | :---: | :--- |
| **A** | Threshold Heuristic (Baseline) | **18672.0** | **10.53%** | **13.56%** | Traditional IoT baseline |
| **B** | + Reinforcement Learning | **17624.6** | **13.75%** | **18.40%** | Adaptive occupancy prediction |
| **C** | + Differential Privacy ($\epsilon = 1.5$) | **19094.0** | **10.67%** | **11.60%** | Formal privacy guarantees |
| **D** | + Adaptive Privacy Controller | **18687.4** | **11.74%** | **13.48%** | Battery-life recovery |

## Deployment Cost Comparison (ATmega328P Arduino Uno)

| Configuration | SRAM (bytes) | Flash (bytes) | Inference Latency | SRAM within 2KB? |
| :--- | :---: | :---: | :---: | :---: |
| **A: Threshold Heuristic** | 0 | 512 | 0.05 ms | ✅ |
| **B: Non-Private Q-Learning** | 864 | 2048 | 1.20 ms | ✅ |
| **C: Fixed-ε DP Q-Learning** | 864 | 2176 | 1.20 ms | ✅ |
| **D: Proposed Adaptive DP** | 864 | 2304 | 1.20 ms | ✅ |

## Policy Action Distribution (30-Seed Averages)

| Configuration | Sleep (Action 0) | Baseline (Action 1) | Wake (Action 2) | Avg Sleep Interval |
| :--- | :---: | :---: | :---: | :---: |
| **A: Threshold Heuristic** | 70.97% | 0.00% | 29.03% | 7.82 min |
| **B: Non-Private Q-Learning** | 62.33% | 18.67% | 19.00% | 7.64 min |
| **C: Fixed-ε DP Q-Learning** | 56.92% | 20.53% | 22.55% | 7.28 min |
| **D: Proposed Adaptive DP** | 58.59% | 19.74% | 21.67% | 7.39 min |
