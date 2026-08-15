import random
import numpy as np
import os
import json
import time
from datetime import datetime

def seed_everything(seed=42):
    random.seed(seed)
    np.random.seed(seed)
    try:
        import torch
        torch.manual_seed(seed)
        if torch.cuda.is_available():
            torch.cuda.manual_seed_all(seed)
    except ImportError:
        pass

def log_experiment_config(experiment_name, seed=42, custom_config=None):
    # Seed
    seed_everything(seed)
    
    # Generate run ID
    run_id = f"run_{int(time.time())}_{random.randint(1000, 9999)}"
    timestamp = datetime.now().isoformat()
    
    # Base Configuration
    config = {
        "alpha": 0.1,
        "gamma": 0.9,
        "epsilon_greedy_init": 0.1,
        "epsilon_decay": 0.9995,
        "epochs": 500
    }
    if custom_config:
        config.update(custom_config)
        
    log_entry = {
        "run_id": run_id,
        "experiment": experiment_name,
        "seed": seed,
        "timestamp": timestamp,
        "configuration": config
    }
    
    config_file = "experiment_configuration.json"
    
    # Read existing configs
    if os.path.exists(config_file):
        try:
            with open(config_file, "r") as f:
                data = json.load(f)
                if not isinstance(data, list):
                    data = [data]
        except Exception:
            data = []
    else:
        data = []
        
    data.append(log_entry)
    
    # Write back
    with open(config_file, "w") as f:
        json.dump(data, f, indent=4)
        
    print(f"[{experiment_name}] Deterministic seed set to {seed}. Config logged (ID: {run_id}).")
    return run_id
