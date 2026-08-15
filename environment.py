import numpy as np

class IoTSensorEnv:
    def __init__(self, data):
        """
        data: List of hourly activities (0 or 1).
        """
        self.data = data
        self.max_steps = len(data)
        self.current_step = 0
        
        # Actions:
        # 0: A1 (10-min sleep) - Minimal energy, high chance of missing events
        # 1: A2 (5-min sleep) - Baseline energy, moderate chance of missing events 
        # 2: A3 (2.5-min sleep) - High energy, low chance of missing events
        self.action_space = [0, 1, 2]
        
        # Energy parameters (tuning to match 720 units/day for Fixed Schedule)
        self.energy_costs = {0: 12.0, 1: 30.0, 2: 60.0} 
        
        # Detection probabilities mapping to actions
        self.prob_detect = {0: 0.5, 1: 0.8, 2: 1.0}
        
        # Battery setup (matched to "30 days flat for fixed schedule of A2")
        self.TOTAL_BATTERY_CAPACITY = 30 * 24 * 30.0  # 30 days * 24 hrs * 30 energy/hr
        self.total_energy_consumed = 0.0

    def reset(self):
        self.current_step = 0
        self.total_energy_consumed = 0.0
        return self._get_state()

    def _get_battery_state(self):
        """0: Low (<20%), 1: Medium (20-80%), 2: High (>80%)"""
        battery_pct = max(0.0, 1.0 - (self.total_energy_consumed / self.TOTAL_BATTERY_CAPACITY))
        if battery_pct < 0.2:
            return 0
        elif battery_pct <= 0.8:
            return 1
        else:
            return 2

    def _get_state(self):
        hour = self.current_step % 24
        # Activity context: Did we detect activity in the last step? Let's simplify to the actual activity of the last hour for state observation
        last_activity = self.data[self.current_step - 1] if self.current_step > 0 else 0
        battery_state = self._get_battery_state()
        return (hour, last_activity, battery_state)

    def step(self, action):
        activity = self.data[self.current_step]
        energy_used = self.energy_costs[action]
        self.total_energy_consumed += energy_used
        
        detected = False
        missed = False
        
        # Reward Retuning
        # activity=1, action=Wake(+2), Baseline(0), Sleep(-4)
        # activity=0, action=Sleep(+1), Baseline(0), Wake(-2)
        reward = 0.0
        
        # We define Action 0 = Sleep, Action 1 = Baseline, Action 2 = Wake
        if activity == 1:
            if action == 2:
                reward = 10.0
                detected = True
            elif action == 1:
                reward = 2.0
                if np.random.rand() <= self.prob_detect[action]:
                    detected = True
                else: missed = True
            elif action == 0:
                reward = -12.0
                missed = True
        else:
            if action == 0:
                reward = 4.0
            elif action == 1:
                reward = 0.0
            elif action == 2:
                reward = -4.0
                
        self.current_step += 1
        done = self.current_step >= self.max_steps
        
        next_state = self._get_state() if not done else None
        
        info = {
            "energy": energy_used,
            "detected": detected,
            "missed": missed,
            "battery_pct": max(0.0, 1.0 - (self.total_energy_consumed / self.TOTAL_BATTERY_CAPACITY))
        }
        
        return next_state, reward, done, info
