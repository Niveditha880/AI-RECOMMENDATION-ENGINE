import pandas as pd
import numpy as np

def preprocess_data(file_path):
    df = pd.read_csv(file_path)

    # Drop unwanted column
    if 'Unnamed: 0' in df.columns:
        df.drop(columns=['Unnamed: 0'], inplace=True)

    # Replace invalid values
    df.replace(['', ' ', 'null', 'None'], np.nan, inplace=True)

    # Convert ID columns to numeric
    df['ID'] = pd.to_numeric(df['ID'], errors='coerce')
    df['ProdID'] = pd.to_numeric(df['ProdID'], errors='coerce')

    # Remove NaN rows
    df.dropna(subset=['ID', 'ProdID'], inplace=True)

    # Remove zero values
    df = df[(df['ID'] != 0) & (df['ProdID'] != 0)]

    # Fill text columns
    text_cols = ['ProductName', 'Category', 'Description']
    for col in text_cols:
        if col in df.columns:
            df[col].fillna("", inplace=True)

    # Clean image URLs
    if 'ImageURL' in df.columns:
        df['ImageURL'] = df['ImageURL'].str.replace('|', '', regex=False)

    # Reset index
    df.reset_index(drop=True, inplace=True)

    return df
