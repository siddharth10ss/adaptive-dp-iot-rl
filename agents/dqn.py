import numpy as np
import random
try:
    import torch
    import torch.nn as nn
    import torch.optim as optim
    import torch.nn.functional as F
    TORCH_AVAILABLE = True
except ImportError:
    TORCH_AVAILABLE = False

if TORCH_AVAILABLE:
    class DQNNetwork(nn.Module):
        def __init__(self, input_dim=3, output_dim=3):
            super(DQNNetwork, self).__init__()
            self.fc1 = nn.Linear(input_dim, 64)
            self.fc2 = nn.Linear(64, 64)
            self.fc3 = nn.Linear(64, output_dim)

        def forward(self, x):
            x = F.relu(self.fc1(x))
            x = F.relu(self.fc2(x))
            return self.fc3(x)

class DQNAgent:
    def __init__(self, alpha=0.001, gamma=0.9, epsilon_greedy=0.1):
        if not TORCH_AVAILABLE:
            raise ImportError("PyTorch is not installed. DQN baseline is unavailable.")
        self.gamma = gamma
        self.epsilon_greedy = epsilon_greedy
        
        self.device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
        self.policy_net = DQNNetwork().to(self.device)
        self.target_net = DQNNetwork().to(self.device)
        self.target_net.load_state_dict(self.policy_net.state_dict())
        self.target_net.eval()
        
        self.optimizer = optim.Adam(self.policy_net.parameters(), lr=alpha)
        self.memory = []
        self.batch_size = 32
        self.memory_capacity = 1000

    def get_action(self, state):
        if np.random.rand() < self.epsilon_greedy:
            return np.random.choice([0, 1, 2])
        else:
            with torch.no_grad():
                state_tensor = torch.FloatTensor(state).unsqueeze(0).to(self.device)
                q_values = self.policy_net(state_tensor)
                return q_values.argmax(dim=1).item()

    def update(self, state, action, reward, next_state):
        self.memory.append((state, action, reward, next_state))
        if len(self.memory) > self.memory_capacity:
            self.memory.pop(0)
            
        if len(self.memory) < self.batch_size:
            return
            
        batch = random.sample(self.memory, self.batch_size)
        state_batch = torch.FloatTensor(np.array([b[0] for b in batch])).to(self.device)
        action_batch = torch.LongTensor(np.array([b[1] for b in batch])).unsqueeze(1).to(self.device)
        reward_batch = torch.FloatTensor(np.array([b[2] for b in batch])).to(self.device)
        next_state_batch = torch.FloatTensor(np.array([b[3] for b in batch])).to(self.device)
        
        q_values = self.policy_net(state_batch).gather(1, action_batch).squeeze()
        with torch.no_grad():
            next_q_values = self.target_net(next_state_batch).max(1)[0]
            target_q_values = reward_batch + self.gamma * next_q_values
            
        loss = F.mse_loss(q_values, target_q_values)
        self.optimizer.zero_grad()
        loss.backward()
        self.optimizer.step()
        
    def get_memory_size_bytes(self):
        param_size = 0
        for param in self.policy_net.parameters():
            param_size += param.nelement() * param.element_size()
        buffer_size = 0
        for buffer in self.policy_net.buffers():
            buffer_size += buffer.nelement() * buffer.element_size()
        return param_size + buffer_size
