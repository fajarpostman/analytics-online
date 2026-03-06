import pandas as pd

def add_features(df):
    df["Revenue"] = df["Quantity"] = df["Price"]
    df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"])
    df["Year"] = df["InvoiceDate"].dt.year
    df["Month"] = df["InvoiceDate"].dt.month

    return df