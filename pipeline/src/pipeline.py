import pandas as pd
import logging
import os
from validator import ERPRecord
from pydantic import ValidationError
from sqlalchemy import create_engine

log_path = os.path.join(os.path.dirname(__file__), "../logs/pipeline.log")
logging.basicConfig(
    filename=log_path, 
    level=logging.INFO, 
    format='%(asctime)s - %(levelname)s - %(message)s'
)

def run_pipeline(input_path, output_path):
    logging.info("Starting the ERP Data Extraction Pipeline...")
    

    try:
        df = pd.read_csv(input_path)
        initial_count = len(df)
        logging.info(f"Loaded {initial_count} records.")
    except Exception as e:
        logging.error(f"Failed to load data: {e}")
        return

    df = df.drop_duplicates()
    df = df.dropna(subset=['vendor_name'])
    df['material_cost'] = df['material_cost'].abs()

    logging.info("Starting strict Pydantic validation...")
    valid_records = []
    
    for record in df.to_dict(orient='records'):
        try:
            valid_record = ERPRecord(**record)
            valid_records.append(valid_record.model_dump())
        except ValidationError:
            pass 

    clean_df = pd.DataFrame(valid_records)
    final_count = len(clean_df)
    
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    clean_df.to_csv(output_path, index=False)
    
    db_url = os.getenv("DATABASE_URL")
    if db_url:
        logging.info("Connecting to PostgreSQL database...")
        try:
            engine = create_engine("postgresql://erp_db_mnan_user:eHXZKwNjgPFqRf98X07OSzJJOPuqo0nA@dpg-d8jvpj9kh4rs73ek5mqg-a.oregon-postgres.render.com/erp_db_mnan?sslmode=require")
            clean_df.to_sql('erp_records', engine, if_exists='replace', index=False)
            logging.info("Successfully loaded all clean data into the 'erp_records' database table.")
        except Exception as e:
            logging.error(f"Database insertion failed: {e}")
    else:
        logging.warning("No DATABASE_URL found. Skipping database insertion. (Are you running via Docker?)")

    logging.info(f"Pipeline finished! Data Integrity Retained: {(final_count / initial_count) * 100:.2f}%")
    print("Pipeline complete! Check logs for details.")

if __name__ == "__main__":
    script_dir = os.path.dirname(os.path.abspath(__file__))
    input_csv = os.path.join(script_dir, "../data/raw_erp_data.csv")
    output_csv = os.path.join(script_dir, "../data/clean_erp_data.csv")
    
    run_pipeline(input_csv, output_csv)