import os
import sys
import time
import random
import csv
import numpy as np
from concurrent.futures import ProcessPoolExecutor, as_completed

# Ensure workspace modules are importable
sys.path.append("d:/Main Projects/DAA project")

from environment import IoTSensorEnv
from data_loader import load_uci_occupancy_dataset
from agents.baseline import FixedScheduleAgent, ThresholdHeuristicAgent
from agents.dp_q_learning import QLearningAgent, NonDPQLearningAgent, AdaptivePrivacyQLearningAgent
from agents.sarsa import SARSAAgent
from logger import ExperimentLogger

def run_single_trial(run_idx, seed, data, epochs, alpha, gamma, epsilon_greedy_init, experiment_dir):
    """Executes all algorithms for a single independent trial."""
    # Seed local state
    random.seed(seed)
    np.random.seed(seed)
    
    # Instantiate local logger point for this process
    run_dir = os.path.join(experiment_dir, f"run_{run_idx}")
    os.makedirs(run_dir, exist_ok=True)
    
    # Path to local CSVs for this run
    local_training_log = os.path.join(run_dir, "training_log_temp.csv")
    local_eval_log = os.path.join(run_dir, "eval_log_temp.csv")
    local_resource_log = os.path.join(run_dir, "resource_log_temp.csv")
    
    # Helper to append to local CSV
    def write_csv_row(path, row):
        with open(path, "a", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(row)

    # Heuristics (no training)
    fixed_agent = FixedScheduleAgent()
    threshold_agent = ThresholdHeuristicAgent(data)
    
    algorithms = [
        "Fixed Schedule",
        "Threshold Heuristic",
        "SARSA",
        "Q-Learning (Non-DP)",
        "Q-Learning (DP, eps=1.0)",
        "Q-Learning (Adaptive DP)"
    ]
    
    # A helper to sample RAM safely
    def get_ram_usage():
        try:
            import psutil
            process = psutil.Process()
            return process.memory_info().rss / (1024 * 1024) # MB
        except Exception:
            return 0.0

    for alg in algorithms:
        training_time = 0.0
        peak_ram = get_ram_usage()
        ram_samples = [peak_ram]
        
        # --- TRAINING PHASE ---
        if alg in ["SARSA", "Q-Learning (Non-DP)", "Q-Learning (DP, eps=1.0)", "Q-Learning (Adaptive DP)"]:
            if alg == "SARSA":
                agent = SARSAAgent(alpha=alpha, gamma=gamma, epsilon_greedy=epsilon_greedy_init)
            elif alg == "Q-Learning (Non-DP)":
                agent = NonDPQLearningAgent(alpha=alpha, gamma=gamma, epsilon_greedy=epsilon_greedy_init)
            elif alg == "Q-Learning (DP, eps=1.0)":
                agent = QLearningAgent(epsilon_dp=1.0, alpha=alpha, gamma=gamma, epsilon_greedy=epsilon_greedy_init)
            elif alg == "Q-Learning (Adaptive DP)":
                agent = AdaptivePrivacyQLearningAgent(alpha=alpha, gamma=gamma, epsilon_greedy=epsilon_greedy_init)
            
            t_start_train = time.time()
            
            # Sub-logs for step-level values
            qtable_log_path = os.path.join(run_dir, f"qtable_log_{alg}.csv")
            reward_log_path = os.path.join(run_dir, f"reward_log_{alg}.csv")
            privacy_log_path = os.path.join(run_dir, f"privacy_log_{alg}.csv")
            
            with open(qtable_log_path, "w", newline="", encoding="utf-8") as f:
                csv.writer(f).writerow(["Episode", "Average Q-value", "Maximum Q-value", "Minimum Q-value", "Q-table Variance"])
            with open(reward_log_path, "w", newline="", encoding="utf-8") as f:
                csv.writer(f).writerow(["Episode", "Total Reward", "Average Reward", "Private Reward", "Normalized Reward", "Noise"])
            if alg in ["Q-Learning (DP, eps=1.0)", "Q-Learning (Adaptive DP)"]:
                with open(privacy_log_path, "w", newline="", encoding="utf-8") as f:
                    csv.writer(f).writerow(["Time Step", "Battery Level", "epsilon_t", "Noise Added", "Noise Magnitude", "Private Reward", "Original Reward"])
            
            for ep in range(1, epochs + 1):
                env_train = IoTSensorEnv(data)
                s = env_train.reset()
                
                total_reward = 0.0
                max_reward = -9999.0
                missed_events = 0
                detected_events = 0
                wake_decisions = 0
                sleep_decisions = 0
                
                total_private_reward = 0.0
                total_normalized_reward = 0.0
                total_noise = 0.0
                
                ep_t_start = time.time()
                inference_times = []
                
                for step in range(len(data)):
                    t_inf_0 = time.time()
                    a = agent.get_action(s)
                    inference_times.append((time.time() - t_inf_0) * 1000.0)
                    
                    s_next, r, done, info = env_train.step(a)
                    
                    if hasattr(agent, "EPSILON_SCHEDULE") and alg == "Q-Learning (Adaptive DP)":
                        agent.epsilon_dp = agent.EPSILON_SCHEDULE.get(s[2], 0.7)
                    
                    agent.update(s, a, r, s_next)
                    
                    total_reward += r
                    max_reward = max(max_reward, r)
                    if info["missed"]: missed_events += 1
                    if info["detected"]: detected_events += 1
                    if a == 2: wake_decisions += 1
                    elif a == 0: sleep_decisions += 1
                    
                    if hasattr(agent, "last_noise"):
                        total_noise += abs(agent.last_noise)
                        total_private_reward += agent.last_private_reward
                        total_normalized_reward += agent.last_original_reward
                        
                        # Step-level privacy logging for run 1 only
                        if run_idx == 1:
                            with open(privacy_log_path, "a", newline="", encoding="utf-8") as pf:
                                csv.writer(pf).writerow([step, s[2], agent.epsilon_dp, agent.last_noise, abs(agent.last_noise), agent.last_private_reward, agent.last_original_reward])
                    
                    s = s_next
                    if done: break
                    
                ep_duration = time.time() - ep_t_start
                avg_inf = np.mean(inference_times)
                
                if ep % 50 == 0:
                    ram_samples.append(get_ram_usage())
                
                # Log Training summary to local run file
                bat_frac = max(0.0, 1.0 - (env_train.total_energy_consumed / env_train.TOTAL_BATTERY_CAPACITY))
                write_csv_row(local_training_log, [
                    ep, total_reward, total_reward / 720.0, max_reward, np.mean(agent.q_table), np.max(agent.q_table),
                    agent.epsilon_greedy, getattr(agent, "epsilon_dp", 0.0) or 0.0, env_train.total_energy_consumed, bat_frac,
                    missed_events, detected_events, wake_decisions, sleep_decisions, ep_duration, avg_inf,
                    seed, alpha, gamma, alg
                ])
                
                # Evolution Q-table
                if (ep in [1, 2, 5, 10]) or (ep % 10 == 0):
                    with open(qtable_log_path, "a", newline="", encoding="utf-8") as qf:
                        csv.writer(qf).writerow([ep, np.mean(agent.q_table), np.max(agent.q_table), np.min(agent.q_table), np.var(agent.q_table)])
                        
                # Evolution Reward
                with open(reward_log_path, "a", newline="", encoding="utf-8") as rf:
                    csv.writer(rf).writerow([ep, total_reward, total_reward / 720.0, total_private_reward, total_normalized_reward, total_noise])
                    
            training_time = time.time() - t_start_train
            agent.is_training = False
            agent.epsilon_greedy = 0.0
        else:
            if alg == "Fixed Schedule":
                agent = fixed_agent
            else:
                agent = threshold_agent
            training_time = 0.0
            
        # --- EVALUATION PHASE ---
        t_start_eval = time.time()
        env_eval = IoTSensorEnv(data)
        state = env_eval.reset()
        
        eval_energy = 0.0
        eval_detected = 0
        eval_missed = 0
        
        sleep_intervals = []
        eval_inference_times = []
        
        battery_log_path = os.path.join(run_dir, f"battery_log_{alg}.csv")
        with open(battery_log_path, "w", newline="", encoding="utf-8") as bf:
            csv.writer(bf).writerow(["Time Step", "Battery %", "Energy Consumed", "Selected Sleep Interval (min)", "Decision Latency (ms)", "Privacy Budget"])
            
        for step in range(len(data)):
            t_inf_0 = time.time()
            if alg == "Fixed Schedule":
                a = 1
            elif alg == "Threshold Heuristic":
                a = agent.get_action(state, env_eval.current_step)
            else:
                a = agent.get_action(state)
            latency = (time.time() - t_inf_0) * 1000.0
            eval_inference_times.append(latency)
            
            interval = 10.0 if a == 0 else (5.0 if a == 1 else 2.5)
            sleep_intervals.append(interval)
            
            next_state, reward, done, info = env_eval.step(a)
            
            # Log step battery to local file
            eps_val = getattr(agent, "epsilon_dp", 0.0) or 0.0
            with open(battery_log_path, "a", newline="", encoding="utf-8") as bf:
                csv.writer(bf).writerow([step, info["battery_pct"], env_eval.total_energy_consumed, interval, latency, eps_val])
            
            eval_energy += info["energy"]
            if info["detected"]: eval_detected += 1
            if info["missed"]: eval_missed += 1
            
            state = next_state
            if done: break
            if info["battery_pct"] <= 0.0:
                break
                
        eval_duration = time.time() - t_start_eval
        completed_hours = step + 1
        alive_days = completed_hours / 24.0
        miss_rate = eval_missed / (eval_detected + eval_missed) if (eval_detected + eval_missed) > 0 else 0.0
        detect_rate = 1.0 - miss_rate
        
        ram_samples.append(get_ram_usage())
        peak_ram = max(ram_samples)
        avg_ram = np.mean(ram_samples)
        
        # Write eval run summary
        write_csv_row(local_eval_log, [
            alg, seed, eval_energy, miss_rate * 100, detect_rate * 100, np.mean(sleep_intervals),
            np.mean(eval_inference_times), np.mean(eval_inference_times), training_time + eval_duration,
            sys.getsizeof(getattr(agent, "q_table", None)) if hasattr(agent, "q_table") else 0,
            getattr(agent, "epsilon_dp", 0.0) or 0.0, alive_days, eval_duration
        ])
        
        # Write resource usage summary
        write_csv_row(local_resource_log, [
            alg, training_time, eval_duration, peak_ram, avg_ram, training_time + eval_duration, np.mean(eval_inference_times)
        ])
        
    return run_idx

def main():
    print("=" * 70)
    print("         RESEARCH-GRADE EXPERIMENTAL RUNNER (30 TRIALS)")
    print("=" * 70)
    
    # 1. Load Dataset
    data = load_uci_occupancy_dataset()
    
    # 2. Setup Main Logger
    logger = ExperimentLogger(base_dir="results", run_prefix="experiment")
    print(f"Results directory: {logger.experiment_dir}\n")
    
    # Hyperparameters
    epochs = 500
    alpha = 0.1
    gamma = 0.9
    epsilon_greedy_init = 1.0
    num_trials = 30
    seed_list = [42 + i for i in range(1, num_trials + 1)]
    
    algorithms = [
        "Fixed Schedule",
        "Threshold Heuristic",
        "SARSA",
        "Q-Learning (Non-DP)",
        "Q-Learning (DP, eps=1.0)",
        "Q-Learning (Adaptive DP)"
    ]
    
    # 3. Parallel Execution of Trials
    print(f"Spawning {num_trials} trials in parallel...")
    t_start = time.time()
    
    # Use max available processes safely
    with ProcessPoolExecutor() as executor:
        futures = {
            executor.submit(
                run_single_trial, run_idx, seed, data, epochs, alpha, gamma, epsilon_greedy_init, logger.experiment_dir
            ): run_idx for run_idx, seed in enumerate(seed_list, start=1)
        }
        
        for future in as_completed(futures):
            run_idx = futures[future]
            try:
                result = future.result()
                print(f"  [Trial Completed] Trial {run_idx} finished successfully.")
            except Exception as exc:
                print(f"  [Trial Failed] Trial {run_idx} generated an exception: {exc}")
                
    print(f"\nAll trials executed in {time.time() - t_start:.2f} seconds.")
    
    # 4. Merge Results
    print("\nMerging trial data and compiling main reports...")
    
    for run_idx in range(1, num_trials + 1):
        run_dir = os.path.join(logger.experiment_dir, f"run_{run_idx}")
        
        # Merge Training Log
        local_train = os.path.join(run_dir, "training_log_temp.csv")
        if os.path.exists(local_train):
            with open(local_train, "r", encoding="utf-8") as lf:
                reader = csv.reader(lf)
                with open(logger.training_log_path, "a", newline="", encoding="utf-8") as gf:
                    writer = csv.writer(gf)
                    for row in reader:
                        writer.writerow(row)
            os.remove(local_train) # delete temporary run-specific summary csv
            
        # Merge Eval Log
        local_eval = os.path.join(run_dir, "eval_log_temp.csv")
        if os.path.exists(local_eval):
            with open(local_eval, "r", encoding="utf-8") as lf:
                reader = csv.reader(lf)
                with open(logger.eval_results_path, "a", newline="", encoding="utf-8") as gf:
                    writer = csv.writer(gf)
                    for row in reader:
                        writer.writerow(row)
            os.remove(local_eval)
            
        # Merge Resource Log
        local_res = os.path.join(run_dir, "resource_log_temp.csv")
        if os.path.exists(local_res):
            with open(local_res, "r", encoding="utf-8") as lf:
                reader = csv.reader(lf)
                with open(logger.resource_usage_path, "a", newline="", encoding="utf-8") as gf:
                    writer = csv.writer(gf)
                    for row in reader:
                        writer.writerow(row)
            os.remove(local_res)
            
    # 5. Export Configurations and Statistics
    logger.export_config(
        dataset="UCI Occupancy (30-day trace)",
        epochs=epochs,
        alpha=alpha,
        gamma=gamma,
        epsilon_greedy=epsilon_greedy_init,
        epsilon_dp=1.0,
        seed_list=seed_list
    )
    
    logger.export_statistics(algorithms)
    logger.generate_summary(
        dataset="UCI Occupancy (30-day trace)",
        epochs=epochs,
        seed_list=seed_list
    )
    
    print("\n" + "=" * 70)
    print("         DATA COLLECTION COMPLETED SUCCESSFULLY!")
    print("=" * 70)
    print(f"Summary Report: [experiment_summary.md](file:///{logger.summary_path.replace(chr(92), '/')})")

if __name__ == "__main__":
    main()
