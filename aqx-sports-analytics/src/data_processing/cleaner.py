import pandas as pd
import numpy as np
from pandas.api.types import is_numeric_dtype

def load_and_clean_data(filepath):
    """
    Load the raw CSV file and clean missing values.
    """
    print(f"Loading data from: {filepath}")

    # Added latin1 encoding to resolve the previous encoding issue
    df = pd.read_csv(filepath, encoding='latin1')

    # Remove completely empty rows and columns
    df.dropna(how='all', inplace=True)
    df.dropna(axis=1, how='all', inplace=True)

    # Fill missing values
    for col in df.columns:
        if is_numeric_dtype(df[col]):
            # Numeric column: replace missing values with the median
            df[col] = df[col].fillna(df[col].median())
        else:
            # Text column: replace missing values with 'Unknown'
            df[col] = df[col].fillna('Unknown')

    print("Data cleaning completed. No missing values remain.")
    return df