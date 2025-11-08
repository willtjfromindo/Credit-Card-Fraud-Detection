# Quick test script
# Testing data loading

import pandas as pd

try:
    df = pd.read_csv('train_eda.csv')
    print(f"Data loaded: {df.shape}")
    print(df.head())
except FileNotFoundError:
    print("Data file not found")

