| Parameter                           | Value                                                                                              |
|:------------------------------------|:---------------------------------------------------------------------------------------------------|
| Learning rate (\alpha)              | 0.02                                                                                               |
| Discount factor (\gamma)            | 0.90                                                                                               |
| Training Episodes                   | 500                                                                                                |
| Epsilon-greedy exploration schedule | Fast Exponential Decay (\epsilon_{greedy} starts at 1.0, decayed by 0.9990 each step)              |
| Proposed Adaptive Privacy Schedule  | High battery (>80%): \epsilon = 1.5 | Medium (20-80%): \epsilon = 1.7 | Low (<20%): \epsilon = 2.2 |
| Actions description                 | Action 0: Sleep (10m interval) | Action 1: Baseline (5m) | Action 2: Wake (2.5m)                   |
| State representation                | State vector: (Hour of day [0-23], Last activity seen [0-1], Battery level [0-2])                  |
| Reward Function                     | Occupancy-aware reward defined in Eq. (X)                                                          |