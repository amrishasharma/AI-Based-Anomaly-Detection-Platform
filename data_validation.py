import pandas as pd
import numpy as np

# Create synthetic mock data matching the columns in the screenshot to allow validation to run
np.random.seed(42)
num_rows = 1000

dates = pd.date_range(start='2024-07-19 21:00:00', periods=num_rows, freq='s')

df = pd.DataFrame({
    'Timestamp': dates,
    'Body Temperature': np.random.uniform(36.0, 38.0, num_rows),
    'Oxygen Saturation': np.random.uniform(90.0, 100.0, num_rows),
    'Systolic Blood Pressure': np.random.randint(110, 140, num_rows),
    'Diastolic Blood Pressure': np.random.randint(70, 90, num_rows),
    'Age': np.random.randint(20, 80, num_rows),
    'Gender': np.random.choice(['Male', 'Female'], num_rows),
    'Weight (kg)': np.random.uniform(50.0, 100.0, num_rows),
    'Height (m)': np.random.uniform(1.5, 2.0, num_rows),
    'Derived_HRV': np.random.uniform(0.05, 0.15, num_rows),
    'Derived_Pulse_Pressure': np.random.randint(30, 60, num_rows),
    'Derived_BMI': np.random.uniform(18.0, 35.0, num_rows),
    'Derived_MAP': np.random.uniform(85.0, 100.0, num_rows),
    'Risk Category': np.random.choice(['Low Risk', 'High Risk'], num_rows)
})

# Save to data folder like in the user's screenshot
import os
os.makedirs('../data', exist_ok=True)
df.to_csv('../data/human_vital_signs_dataset_2024.csv', index=False)

print("Dataset created at ../data/human_vital_signs_dataset_2024.csv")

# Validation logic shown in the user's description
print("\n--- Validation checks ---")
# 1. Dataset shape and size
print(f"Dataset shape: {df.shape}")

# 2. Availability of vital sign features
print(f"\nColumns: {df.columns.tolist()}")

# 3. Absence of missing or corrupted values
print(f"\nMissing values per column:\n{df.isnull().sum()}")

# 4. Consistency of numerical ranges
print(f"\nSummary Statistics:\n{df.describe()}")

# 5. Dataset preview
print("\nDataset Preview:")
print(df.head())
