| Parameter                               | Value                                                                      |
|:----------------------------------------|:---------------------------------------------------------------------------|
| Occupancy Dataset                       | UCI Occupancy Detection Dataset (datatraining.txt)                         |
| Total Deployment Duration               | 30 Days (720 Hours)                                                        |
| UCI Activity Time Resolution            | 1-Minute Resampled to Hourly Max (1 if active in hour, else 0)             |
| State Space Dimensions                  | 24 Hours x 2 Activity x 3 Battery States = 144 States                      |
| Action Space Dimensions                 | 3 Actions                                                                  |
| Energy Costs (Actions 0, 1, 2)          | Action 0: 12.0 units | Action 1: 30.0 units | Action 2: 60.0 units         |
| Detection Probability (Actions 0, 1, 2) | Action 0: 0.50 (Sleep) | Action 1: 0.80 (Baseline) | Action 2: 1.00 (Wake) |
| Total Battery Capacity                  | 21,600 Energy Units                                                        |