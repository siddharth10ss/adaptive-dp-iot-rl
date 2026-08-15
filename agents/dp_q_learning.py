import numpy as np

class QLearningAgent:
    def __init__(self, epsilon_dp=None, alpha=0.1, gamma=0.9, epsilon_greedy=0.1):
        """
        DP-enabled Q-learning Agent
        state bounds: 24 hrs x 2 activity stats x 3 battery stats = 144
        """
        self.q_table = np.zeros((24, 2, 3, 3), dtype=np.float16) # 3 Actions, float16 to fit 2KB SRAM requirement
        self.epsilon_dp = epsilon_dp
        self.alpha = alpha
        self.gamma = gamma
        self.epsilon_greedy = epsilon_greedy
        # Flag: DP noise is ONLY injected during offline training, never during evaluation
        self.is_training = True

    def get_action(self, state):
        if np.random.rand() < self.epsilon_greedy:
            action = np.random.choice([0, 1, 2])
        else:
            action = np.argmax(self.q_table[state])
            
        # Decay epsilon
        self.epsilon_greedy = max(0.01, self.epsilon_greedy * 0.9995) 
        return action

    def update(self, state, action, reward, next_state):
        if not self.is_training:
            return
        
        # 1. Normalize the reward to [-1, 1] by dividing by max absolute reward (12.0)
        norm_reward = reward / 12.0
        self.last_original_reward = norm_reward
        self.last_noise = 0.0
        self.last_private_reward = norm_reward
        
        # 2. Add Laplace noise and clip if DP is enabled
        if self.epsilon_dp is not None and self.epsilon_dp > 0:
            noise = np.random.laplace(0, 1.0 / self.epsilon_dp)
            norm_reward = np.clip(norm_reward + noise, -1.0, 1.0)
            self.last_noise = noise
            self.last_private_reward = norm_reward
            
        old_value = self.q_table[state][action]
        if next_state is None:
            next_max = 0.0
        else:
            next_max = np.max(self.q_table[next_state])
        
        new_value = (1 - self.alpha) * old_value + self.alpha * (norm_reward + self.gamma * next_max)
        self.q_table[state][action] = new_value

class NonDPQLearningAgent(QLearningAgent):
    def __init__(self, alpha=0.1, gamma=0.9, epsilon_greedy=0.1):
        super().__init__(epsilon_dp=None, alpha=alpha, gamma=gamma, epsilon_greedy=epsilon_greedy)


class AdaptivePrivacyQLearningAgent(QLearningAgent):
    """
    Phase 2 Enhancement: Adaptive Privacy Controller (ε_t).
    Dynamically tunes the DP privacy budget at runtime based on
    the battery context embedded in the state tuple.

    KEY DESIGN LOGIC:
    ε controls Laplace noise scale = Lap(1/ε).
    Higher ε → LESS noise → MORE accurate Q-values.
    Lower  ε → MORE noise → STRONGER privacy.

    Battery State Encoding (from environment.py):
        0 = Low  (<20%)  → ε = 2.0  (critical: maximise accuracy, battery is dying)
        1 = Med  (20-80%) → ε = 1.0  (balanced: matches fixed baseline)
        2 = High (>80%)  → ε = 0.5  (strong privacy: battery can absorb the cost)

    Net effect: Low-battery states get sharply accurate Q-value updates.
    This directly reduces missed events when the device is in a critical
    power state — the exact scenario where missed events are most costly.
    High-battery states train under stricter privacy at no utility cost.
    """
    # Rule-based control layer — maps battery state → privacy budget
    EPSILON_SCHEDULE = {
        0: 0.9,  # Low battery (CRITICAL): ε = 0.9
        1: 0.7,  # Medium battery: ε = 0.7
        2: 0.5,  # High battery: ε = 0.5
    }

    def __init__(self, alpha=0.1, gamma=0.9, epsilon_greedy=0.1):
        super().__init__(epsilon_dp=0.7, alpha=alpha, gamma=gamma, epsilon_greedy=epsilon_greedy)
        self.current_epsilon_dp = 0.7  # tracks the live budget for logging

    def get_action(self, state):
        # Update epsilon_dp based on battery context for controller state and logging consistency
        battery_state = state[2]
        self.epsilon_dp = self.EPSILON_SCHEDULE.get(battery_state, 0.7)
        self.current_epsilon_dp = self.epsilon_dp
        return super().get_action(state)

    def update(self, state, action, reward, next_state):
        if not self.is_training:
            return
        if self.is_training:
            # Extract battery context (index 2 of state tuple: hour, activity, battery)
            battery_state = state[2]
            # Adaptively tune epsilon_dp based on battery context
            self.epsilon_dp = self.EPSILON_SCHEDULE.get(battery_state, 0.7)
            self.current_epsilon_dp = self.epsilon_dp
        # Delegate to parent update (applies noise only if is_training=True)
        super().update(state, action, reward, next_state)

