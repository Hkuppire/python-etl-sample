import pandas as pd
import pyarrow as pa
import pyarrow.parquet as pq
import logging
import os

logging.basicConfig(
    level=logging.INFO, 
    format="%(asctime)s - %(levelname)s - %(message)s"
)

def extract(file_path):
    logging.info("Extracting data from CSV...")
    return pd.read_csv(file_path)

def transform(df):
    logging.info("Transforming data...")
    df.columns = df.columns.str.lower()
    df = df.drop_duplicates()
    df.fillna("Unknown", inplace=True)
    return df

def load(df, output_path):
    logging.info("Loading data to Parquet...")
    table = pa.Table.from_pandas(df)
    pq.write_table(table, output_path)
    logging.info(f"Saved cleaned data to {output_path}")

if __name__ == "__main__":
    input_file = "input_data.csv"  # sample input
    output_file = "clean_data.parquet"

    if os.path.exists(input_file):
        df_raw = extract(input_file)
        df_clean = transform(df_raw)
        load(df_clean, output_file)
    else:
        logging.error("input_data.csv not found! Upload a sample CSV to test pipeline.")
