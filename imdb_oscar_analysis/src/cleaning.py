import pandas as pd

def clean_movies(df):
    df["release_date"] = pd.to_datetime(df["release_date"], errors="coerce")
    df["rating"] = df["rating"].fillna("Unknown")
    return df