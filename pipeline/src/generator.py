import pandas as pd
from faker import Faker
import random
import os

# 1. Update the locale to Indian English
fake = Faker('en_IN')

def generate_raw_erp_data(num_records=150000, output_file="../data/raw_erp_data.csv"):
    print(f"Generating {num_records} records... This might take a minute.")

    data = []
    for i in range(num_records):
        record = {
            "transaction_id": f"TRX-{fake.unique.random_int(min=100000, max=999999)}",
            "date": fake.date_between(start_date="-2y", end_date="today").strftime("%Y-%m-%d"),
            "vendor_name": fake.company(),
            # 2. Scale the costs for INR (₹5,000 to ₹5,00,000)
            "material_cost": round(random.uniform(5000.0, 500000.0), 2),
            "labor_hours": round(random.uniform(5.0, 100.0), 1),
            "status": random.choice(["Completed", "Pending", "In Progress", "Cancelled"])
        }
        data.append(record)

    df = pd.DataFrame(data)

    print("Injecting realistic errors to make the data 'messy'...")
    
    neg_indices = df.sample(frac=0.02).index 
    df.loc[neg_indices, 'material_cost'] = df.loc[neg_indices, 'material_cost'] * -1

    null_indices = df.sample(frac=0.05).index 
    df.loc[null_indices, 'vendor_name'] = None

    duplicates = df.sample(frac=0.03) 
    df = pd.concat([df, duplicates], ignore_index=True)

    bad_date_indices = df.sample(frac=0.01).index
    df.loc[bad_date_indices, 'date'] = "12/12/2024" 

    df = df.sample(frac=1).reset_index(drop=True)

    os.makedirs(os.path.dirname(output_file), exist_ok=True)

    df.to_csv(output_file, index=False)
    print(f"Done! Saved {len(df)} messy records to {output_file}")

if __name__ == "__main__":
    script_dir = os.path.dirname(os.path.abspath(__file__))
    output_path = os.path.join(script_dir, "../data/raw_erp_data.csv")
    
    generate_raw_erp_data(output_file=output_path)