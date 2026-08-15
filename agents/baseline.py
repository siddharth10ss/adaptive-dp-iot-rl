import numpy as np

class FixedScheduleAgent:
    def __init__(self):
        """Action 1 (A2 - 5-min sleep baseline)"""
        pass
        
    def get_action(self, state):
        return 1 # Always return fixed action

    def update(self, state, action, reward, next_state):
        pass # Doesn't learn


class ThresholdHeuristicAgent:
    def __init__(self, data):
        self.data_history = data
        self.current_step = 0
        
    def get_action(self, state, current_step):
        # Check rule: wake if 2 or more activation events recorded in the LAST HOUR (last step)
        if current_step >= 1:
            recent_activity = self.data_history[current_step - 1]
            if recent_activity >= 1: # In boolean data (1 is act), we'll simplify to 'if activity last hour, wake up aggressive'
                return 2  # Wake up (Responsive A3)
        return 0  # Sleep (A1)

    def update(self, state, action, reward, next_state):
        pass
