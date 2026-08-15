import numpy as np

class SARSAAgent:
    def __init__(self, state_size=144, action_size=3, alpha=0.1, gamma=0.9, epsilon_greedy=0.1):
        self.state_size = state_size
        self.action_size = action_size
        self.alpha = alpha
        self.gamma = gamma
        self.epsilon_greedy = epsilon_greedy
        # Uses explicit 16-bit float to match the strict 2KB Arduino SRAM proof
        self.q_table = np.zeros((24, 2, 3, action_size), dtype=np.float16)
        self.is_training = True

    def get_action(self, state_index):
        """Epsilon-greedy on-policy action selection."""
        s_idx = tuple(state_index)
        if np.random.rand() < self.epsilon_greedy:
            return int(np.random.randint(self.action_size))
        return int(np.argmax(self.q_table[s_idx]))

    def update(self, state, action, reward, next_state):
        """Standard SARSA Update specifically utilizing the generated next_action."""
        if not self.is_training:
            return
        s_tuple = tuple(state)
        current_q = self.q_table[s_tuple][action]
        
        if next_state is None:
            next_q = 0.0
        else:
            ns_tuple = tuple(next_state)
            next_action = self.get_action(ns_tuple)
            next_q = self.q_table[ns_tuple][next_action]
        
        # Normalize the reward to [-1, 1] by dividing by max absolute reward (12.0)
        norm_reward = reward / 12.0
        
        # Q(S,A) <- Q(S,A) + alpha * [R + gamma * Q(S', A') - Q(S, A)]
        new_q = current_q + self.alpha * (norm_reward + self.gamma * next_q - current_q)
        self.q_table[s_tuple][action] = new_q
        
        # Simple exploration decay
        self.epsilon_greedy = max(0.01, self.epsilon_greedy * 0.9995)
