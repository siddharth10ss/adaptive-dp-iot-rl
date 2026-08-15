import numpy as np
from agents.sarsa import SARSAAgent

class ExpectedSARSAAgent(SARSAAgent):
    def update(self, state, action, reward, next_state):
        """Expected SARSA Update: calculates target as expectation over actions."""
        if not self.is_training:
            return
        s_tuple = tuple(state)
        current_q = self.q_table[s_tuple][action]
        
        if next_state is None:
            expected_q = 0.0
        else:
            ns_tuple = tuple(next_state)
            # Find the greedy action (argmax Q)
            greedy_action = np.argmax(self.q_table[ns_tuple])
            
            # Policy probabilities: pi(a|s')
            # pi(a'|s') = (1 - epsilon) + epsilon/3 for greedy action
            # pi(a'|s') = epsilon/3 for non-greedy actions
            expected_q = 0.0
            for a in range(self.action_size):
                if a == greedy_action:
                    prob = (1.0 - self.epsilon_greedy) + (self.epsilon_greedy / self.action_size)
                else:
                    prob = self.epsilon_greedy / self.action_size
                expected_q += prob * self.q_table[ns_tuple][a]
        
        # Normalize the reward to [-1, 1] by dividing by max absolute reward (12.0)
        norm_reward = reward / 12.0
        
        # Update equation:
        # Q(S,A) <- Q(S,A) + alpha * [R + gamma * Expected_Q(S') - Q(S, A)]
        new_q = current_q + self.alpha * (norm_reward + self.gamma * expected_q - current_q)
        self.q_table[s_tuple][action] = new_q
        
        # Exploration decay
        self.epsilon_greedy = max(0.01, self.epsilon_greedy * 0.9995)
