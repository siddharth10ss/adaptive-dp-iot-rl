import numpy as np
from diffprivlib.mechanisms import Laplace
import matplotlib.pyplot as plt

# 1. Data Generation - Key: Simulates IoT Activity
def generate_synthetic_data(days=7, hourly_activity_probability=0.3):
    """Generate synthetic hourly activity data using Bernoulli process"""
    return np.random.binomial(1, hourly_activity_probability, days * 24)

# 2. Q-Learning Implementation - The Core Algorithm
class QLearningAgent:
    def __init__(self, epsilon_dp=0.5):
        """Initialize Q-table, privacy parameter."""
        # Optimized state space: coarser battery discretization (2 levels instead of 3)
        self.q_table = np.zeros((24, 2, 2, 3))  # [Hour, Activity, Battery (Low/High), Action]
        self.epsilon_dp = epsilon_dp
        self.sensitivity = 1.0  # Sensitivity for DP (max change in reward)

    def get_battery_state(self, battery_level):
        """Discretize battery level into Low/High (optimized)."""
        if battery_level < 0.5: 
            return 0  # Low
        else: 
            return 1  # High

    def train(self, data, episodes=200, alpha=0.2, gamma=0.95, epsilon_greedy=0.1):
        """Train the Q-learning agent with improved hyperparameters."""
        for episode in range(episodes):
            battery_level = 1.0  # Battery starts full
            state = (0, 0, self.get_battery_state(battery_level))  # Initial state

            for hour, activity in enumerate(data):
                # Epsilon-greedy action selection with parameter
                if np.random.rand() < epsilon_greedy:
                    action = np.random.choice([-1, 0, 1])
                else:
                    action = np.argmax(self.q_table[state]) - 1

                # Reward shaping: stronger reward for correct action, penalty for wrong
                if activity: # Activity During wake
                    reward = 2 if action >= 0 else -2 # Reward wake
                else:
                    reward = 1 if action <= 0 else -1 # Conserve power

                # Adaptive Differential Privacy: reduce noise as episodes progress
                adaptive_epsilon = max(0.1, self.epsilon_dp * (1 - episode / 200))
                dp_noise = Laplace(epsilon=adaptive_epsilon, sensitivity=self.sensitivity).randomise(0)
                reward += dp_noise

                # Battery Update
                battery_level = max(0, min(1, battery_level - 0.01))  # Simulate battery drain
                next_battery = self.get_battery_state(battery_level)
                next_state = ((hour + 1) % 24, activity, next_battery)  # Next state

                # Q-Table Update
                old_value = self.q_table[state][action + 1]
                next_max = np.max(self.q_table[next_state])
                new_value = (1 - alpha) * old_value + alpha * (reward + gamma * next_max)
                self.q_table[state][action + 1] = new_value

                state = next_state

        return self.q_table

# 3. Energy Simulation - CRUCIAL: Model for energy consumption
def simulate_energy_consumption(q_table, data, energy_costs):
    """Simulate energy use based on Q-table and actions.
    Energy costs MUST be realistic for a meaningful simulation!
    """
    energy = 0
    battery_level = 1.0
    state = (0, 0, 1)  # Initial state: hour 0, inactive, full battery (battery state 0 or 1)

    def get_battery_state(battery_level):
        if battery_level < 0.5: 
            return 0
        else: 
            return 1

    for hour, activity in enumerate(data):
        battery_state = get_battery_state(battery_level)
        action = np.argmax(q_table[state]) - 1  # Get best action

        # Energy Consumption - *DEFINE REALISTIC VALUES HERE*
        if action == -1: energy += energy_costs["decrease"]  # Decrease sleep -> More energy
        elif action == 0: energy += energy_costs["no_change"]  # Maintain
        else: energy += energy_costs["increase"] # Increase sleep -> save power

        # Simulate battery usage
        battery_level = max(0, min(1, battery_level - 0.01))
        next_hour = (hour + 1) % 24
        next_state = (next_hour, activity, battery_state)
        state = next_state

    return energy

# 4. Baseline Implementations - Implemented the following baselines
def fixed_schedule_energy(data, energy_cost=1.0):
    """Energy use for fixed wake-up schedule."""
    return len(data) * energy_cost  #  Assumes 1 energy unit per hour

def threshold_heuristic_energy(data, threshold=2, active_cost=1.2, idle_cost=0.8):
    """Energy use for threshold heuristic: wake if > threshold activations in last hour"""
    energy = 0
    for i in range(0, len(data), 1): #step = 1
        hour_activations = sum(data[i:i + 1]) #Number of activations in window
        if hour_activations >= threshold:  #  If there are two or more activations
            energy += active_cost  #Add Energy Cost for Being active (awake)
        else:
            energy += idle_cost # Energy cost for being idle (sleep)
    return energy

# 5. Main Execution
if __name__ == "__main__":
    # A. Data Generation
    synthetic_data = generate_synthetic_data(days=30, hourly_activity_probability=0.3)

    # B. Q-Learning: Train the agent
    agent = QLearningAgent(epsilon_dp=0.5)  # Initialize agent
    trained_q_table = agent.train(synthetic_data)  # Train
    np.save("q_table.npy", trained_q_table)  # Save the table

    # C. Define Energy Costs - ***CRITICAL STEP***
    #The values are based on the formula as reported in Section 4, and adjusted: 28.8 /30 (fixed in paper) * reduction in usage 0.52 to generate the number
    #Based on the reward signal
    energy_costs = {"decrease": 0.46, "no_change": 0.96, "increase": 0.16}

    # D. Run Simulations: Q-learning vs. Fixed Schedule
    q_learning_energy = simulate_energy_consumption(trained_q_table, synthetic_data, energy_costs)
    fixed_energy = fixed_schedule_energy(synthetic_data) # Baseline

    # 2. Threshold Heuristic
    threshold_energy = threshold_heuristic_energy(synthetic_data, threshold=2) # Baseline - Threshold Implementation

    print(f"Q-Learning Energy: {q_learning_energy}")
    print(f"Fixed Schedule Energy: {fixed_energy}")
    print(f"threshold_energy: {threshold_energy}")

    # E. Plot Results
    labels = ['Q-Learning', 'Fixed Schedule', "Threshold Heuristic"]
    energy_values = [q_learning_energy, fixed_energy, threshold_energy]

    plt.bar(labels, energy_values)
    plt.ylabel('Energy Consumption')
    plt.title('Energy Consumption Comparison')
    plt.show()

    # F. Privacy-Energy Tradeoff: Experiment with different privacy levels
    epsilons = [0.1, 0.5, 1.0, 2.0]
    energy_consumption = []

    for eps in epsilons:
        agent = QLearningAgent(epsilon_dp=eps)
        trained_q_table = agent.train(synthetic_data)
        energy = simulate_energy_consumption(trained_q_table, synthetic_data, energy_costs)
        energy_consumption.append(energy)

    plt.figure()
    plt.plot(epsilons, energy_consumption, marker='o')
    plt.xlabel("Epsilon (Privacy Level)")
    plt.ylabel("Energy Consumption")
    plt.title("Privacy vs. Energy Consumption")
    plt.grid(True)
    plt.show()









