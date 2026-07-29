import pandas as pd
import os
from sklearn.preprocessing import LabelEncoder
from src.data_processing.cleaner import load_and_clean_data

def generate_features(df):
    """
    Convert text columns into numerical values using label encoding.
    """
    le = LabelEncoder()
    df_processed = df.copy()

    for col in df_processed.columns:
        if df_processed[col].dtype == 'object':
            # Create a new encoded column (e.g., 'Team' becomes 'Team_encoded' with numeric values)
            new_col_name = f"{col}_encoded"
            df_processed[new_col_name] = le.fit_transform(df_processed[col].astype(str))

    print(f"Feature engineering completed. {len(df_processed.columns)} columns are ready.")
    return df_processed

if __name__ == "__main__":
    # Define file paths (assuming the script is executed from the project root)
    RAW_DATA_PATH = "data/raw/NBA Finals and MVP.csv"
    PROCESSED_DATA_PATH = "data/processed/nba_processed.csv"

    # Execute the data processing pipeline
    df_clean = load_and_clean_data(RAW_DATA_PATH)
    df_final = generate_features(df_clean)

    # Save the processed dataset
    df_final.to_csv(PROCESSED_DATA_PATH, index=False)
    print(f"SUCCESS: Processed data saved to {PROCESSED_DATA_PATH}")