# Dataset Integrity Report

- **Total Rows in master_results.csv**: 510
- **Total Columns in master_results.csv**: 13
- **Column Names**: `['phase', 'config_id', 'method', 'seed', 'energy', 'miss_rate', 'battery_remaining', 'avg_sleep_interval', 'avg_eps_greedy', 'conv_episode', 'sram', 'flash', 'latency']`

### Phase Row Counts:
  - **phase6_benchmark**: 210 rows
  - **phase10_exploration**: 180 rows
  - **phase9_ablation**: 120 rows

### Configuration and Method Counts by Phase:

#### Phase: phase6_benchmark
- Unique Methods: 7
- Unique Config IDs: 2
  - Method `Fixed Schedule`: 30 rows
  - Method `Threshold Heuristic`: 30 rows
  - Method `SARSA`: 30 rows
  - Method `Expected SARSA`: 30 rows
  - Method `Q-Learning (Non-DP)`: 30 rows
  - Method `Q-Learning (DP, Fixed ε=1.0)`: 30 rows
  - Method `Proposed Adaptive DP Q-Learning`: 30 rows
- Config IDs: ['Baseline', 'D']
- Seed Range: 100 to 129 (Total unique: 30)

#### Phase: phase9_ablation
- Unique Methods: 4
- Unique Config IDs: 4
  - Method `Threshold Heuristic`: 30 rows
  - Method `Q-Learning (Non-DP)`: 30 rows
  - Method `Q-Learning (DP, Fixed ε=1.5)`: 30 rows
  - Method `Proposed Adaptive DP Q-Learning`: 30 rows
- Config IDs: ['A', 'B', 'C', 'D']
- Seed Range: 100 to 129 (Total unique: 30)

#### Phase: phase10_exploration
- Unique Methods: 6
- Unique Config IDs: 6
  - Method `Schedule 1`: 30 rows
  - Method `Schedule 2`: 30 rows
  - Method `Schedule 3`: 30 rows
  - Method `Schedule 4`: 30 rows
  - Method `Schedule 5`: 30 rows
  - Method `Schedule 6`: 30 rows
- Config IDs: ['Schedule_1', 'Schedule_2', 'Schedule_3', 'Schedule_4', 'Schedule_5', 'Schedule_6']
- Seed Range: 100 to 129 (Total unique: 30)

### Duplicate Row Check:
- **Number of duplicate rows (phase, config, method, seed)**: 0

### Missing Values Check (master_results.csv):
  - No missing values found in `master_results.csv`.

### Impossible Values Check:
  - No impossible values found (energy >= 0, metrics in [0, 100]).

### CSV vs XLSX Consistency Check:
- CSV Shape: (510, 13)
- XLSX Shape: (510, 13)
- Shapes match: **True**
- Column names match: **True**
  - **100% Value Consistency**: All values in `master_results.csv` and `master_results.xlsx` match exactly.