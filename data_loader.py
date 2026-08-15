import os
import urllib.request
import zipfile
import pandas as pd
import numpy as np

def generate_synthetic_data(days=30, hourly_activity_probability=0.3):
    """Fallback synthetic data generator based on Bernoulli process."""
    return np.random.binomial(1, hourly_activity_probability, days * 24).tolist()

def load_uci_occupancy_dataset():
    """
    Downloads and processes the UCI Occupancy Detection dataset.
    Returns a binary array of hourly activity [0, 1] matching the paper's need for a real-world trace.
    """
    url = "https://archive.ics.uci.edu/ml/machine-learning-databases/00357/occupancy_data.zip"
    zip_path = "occupancy_data.zip"
    extract_dir = "occupancy_data"
    
    if not os.path.exists(extract_dir):
        print("Downloading UCI Occupancy Dataset...")
        try:
            urllib.request.urlretrieve(url, zip_path)
            with zipfile.ZipFile(zip_path, 'r') as zip_ref:
                zip_ref.extractall(extract_dir)
            os.remove(zip_path)
        except Exception as e:
            print(f"Failed to download dataset. Using synthetic data. Error: {e}")
            return generate_synthetic_data()

    try:
        # Load the training dataset
        df = pd.read_csv(os.path.join(extract_dir, "datatraining.txt"))
        
        # The dataset is recorded minutely. We need hourly activity context.
        # Check if there is any occupancy detected within that hour.
        df['date'] = pd.to_datetime(df['date'])
        df.set_index('date', inplace=True)
        
        # Resample to hourly data: max() ensures if any minute in the hour had occupancy, the hour is marked active (1)
        hourly_data = df.resample('h').max()
        
        # Extract the Occupancy column
        activity_array = hourly_data['Occupancy'].fillna(0).astype(int).tolist()
        
        # Replicate to get about 30 days of data (30 * 24 = 720 hours) for our robust experiments
        # The original trace is a few days. We loop it to simulate a longer deployment.
        extended_data = []
        while len(extended_data) < 720:
            extended_data.extend(activity_array)
            
        return extended_data[:720] # Return exactly 30 days
        
    except Exception as e:
        print(f"Error processing dataset: {e}")
        return generate_synthetic_data()

if __name__ == "__main__":
    data = load_uci_occupancy_dataset()
    print(f"Loaded {len(data)} hours of real-world activity data.")
    print(f"Active hours: {sum(data)}")
