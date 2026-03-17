import pandas as pd
import numpy as np

# Optimized types for your 1 million rows
dtype_mapping = {
    'SeqID': 'str', 'Agency': 'category', 'SubAgency': 'category',
    'Accident': 'category', 'Belts': 'category', 'Personal Injury': 'category',
    'Property Damage': 'category', 'Fatal': 'category', 'Commercial License': 'category',
    'HAZMAT': 'category', 'Commercial Vehicle': 'category', 'Alcohol': 'category',
    'Work Zone': 'category', 'State': 'category', 'VehicleType': 'category',
    'Year': 'float32', 'Violation Type': 'category', 'Race': 'category',
    'Gender': 'category', 'Arrest Type': 'category', 'Latitude': 'float32', 'Longitude': 'float32'
}

def clean_traffic_data(file_path):
    print(f"--- Day 1: Starting Cleaning for {file_path} ---")
    
    # Load data with memory optimization
    df = pd.read_csv(file_path, dtype=dtype_mapping, low_memory=False)
    print(f"Loaded {len(df):,} rows.")

    # 1. Standardize Date and Time
    print("Converting Date and Time...")
    df['Date Of Stop'] = pd.to_datetime(df['Date Of Stop'], errors='coerce')
    
    # 2. Convert Boolean columns (Yes/No -> True/False)
    print("Standardizing Yes/No columns...")
    bool_cols = ['Accident', 'Belts', 'Personal Injury', 'Property Damage', 'Fatal', 
                 'Commercial License', 'HAZMAT', 'Commercial Vehicle', 'Alcohol', 'Work Zone']
    for col in bool_cols:
        df[col] = df[col].map({'Yes': True, 'No': False}).fillna(False).astype(bool)

    # 3. Fix Coordinates (Replace 0.0 with NaN)
    print("Cleaning Latitude/Longitude...")
    df['Latitude'] = df['Latitude'].replace(0, np.nan)
    df['Longitude'] = df['Longitude'].replace(0, np.nan)
    
    # 4. Remove Duplicates
    df = df.drop_duplicates()
    
    # 5. Save the result for Day 2
    output = 'Traffic_Violations_Cleaned_Day1.csv'
    df.to_csv(output, index=False)
    print(f"--- Day 1 Success! File saved as: {output} ---")

if __name__ == "__main__":
    clean_traffic_data('Traffic_Violations.csv')
