from src.data.load_data import load_retail_data
from src.data.clean_data import clean_retail_data
from src.feature.feature_engineering import add_features

import pandas as pd

RAW_PATH = "data/raw/online_retail_II.xlsx"
OUTPUT_PATH = "data/processed/clean_retail.csv"

df = load_retail_data(RAW_PATH)
df = clean_retail_data(df)
df = add_features(df)
df.to_csv(OUTPUT_PATH, index=False)
print("Pipeline completed")