import pandas as pd
import numpy as np

# Optimized types to save memory
dtype_mapping = {
    'SeqID': 'str', 'Agency': 'category', 'SubAgency': 'category',
    'Accident': 'bool', 'Belts': 'bool', 'Personal Injury': 'bool',
    'Property Damage': 'bool', 'Fatal': 'bool', 'Commercial License': 'bool',
    'HAZMAT': 'bool', 'Commercial Vehicle': 'bool', 'Alcohol': 'bool',
    'Work Zone': 'bool', 'State': 'category', 'VehicleType': 'category',
    'Year': 'float32', 'Violation Type': 'category', 'Race': 'category',
    'Gender': 'category', 'Arrest Type': 'category', 'Latitude': 'float32', 'Longitude': 'float32'
}

def run_day2_optimized():
    print("--- Day 2: Starting Optimized Cleaning ---")
    
    # 1. Load data with optimized dtypes to keep memory low
    df = pd.read_csv('Traffic_Violations_Cleaned_Day1.csv', dtype=dtype_mapping, low_memory=False)
    print(f"Loaded {len(df):,} rows. Current memory: {df.memory_usage().sum() / 1e9:.2f} GB")

    # 2. Convert Date once (using a faster method)
    df['Date Of Stop'] = pd.to_datetime(df['Date Of Stop'], errors='coerce')
    
    # 3. Feature Engineering (Time-based)
    print("Creating time features...")
    df['Hour'] = df['Date Of Stop'].dt.hour.astype('uint8') # Smallest integer type
    df['DayOfWeek'] = df['Date Of Stop'].dt.day_name().astype('category')
    
    # 4. Categorize Violations (Using a faster mapping)
    print("Categorizing violations...")
    def quick_cat(desc):
        desc = str(desc).lower()
        if 'speed' in desc: return 'Speeding'
        if 'license' in desc or 'reg' in desc: return 'Docs'
        if 'belt' in desc: return 'Seatbelt'
        if 'alcohol' in desc or 'dui' in desc: return 'DUI'
        return 'Other'
    
    df['ViolationCategory'] = df['Description'].apply(quick_cat).astype('category')

    # 5. Clean Coordinates
    print("Cleaning coordinates...")
    df['Latitude'] = df['Latitude'].replace(0, np.nan)
    df['Longitude'] = df['Longitude'].replace(0, np.nan)

    # 6. Save immediately to free up memory
    output = 'Traffic_Violations_Cleaned_Engineered_Day2.csv'
    print(f"Saving to {output}...")
    df.to_csv(output, index=False)
    print("--- Day 2 Success! ---")

if __name__ == "__main__":
    run_day2_optimized()
