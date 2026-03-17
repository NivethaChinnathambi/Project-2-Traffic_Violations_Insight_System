import pandas as pd
from sqlalchemy import create_engine
import time

# --- MySQL Configuration (Using your proven settings) ---
# Note: We are using 'traffic_db' as the database name
engine = create_engine('mysql+mysqlconnector://root:MahatMahisha%4024@localhost/traffic_db')

def upload_to_mysql():
    print("--- Starting MySQL Migration (Using Proven Base Environment) ---")
    
    try:
        # 1. Load the Cleaned Data from Day 2
        print("Loading cleaned CSV data (2 million rows)...")
        df = pd.read_csv("Traffic_Violations_Cleaned_Engineered_Day2.csv", low_memory=False)
        
        # 2. Upload to MySQL in Chunks (Best for 2 million rows)
        print(f"Uploading {len(df):,} rows to MySQL table 'violations'...")
        start_time = time.time()
        
        # We use chunksize=10000 to ensure stability
        df.to_sql(name='violations', con=engine, if_exists='replace', index=False, chunksize=10000)
        
        end_time = time.time()
        print(f"--- Migration Success! ---")
        print(f"Time taken: {(end_time - start_time) / 60:.2f} minutes")
        
    except Exception as e:
        print(f"--- Error: {e} ---")
        print("\nPossible fixes:")
        print("1. Ensure you ran 'CREATE DATABASE traffic_db;' in MySQL Workbench.")
        print("2. Ensure you are running this in the (base) environment.")

if __name__ == "__main__":
    upload_to_mysql()
