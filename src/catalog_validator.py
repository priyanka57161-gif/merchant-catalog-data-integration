
import pandas as pd


REQUIRED_COLUMNS = ["product_id", "product_name", "price", "category"]


def validate_catalog(df):
    errors = []

    for column in REQUIRED_COLUMNS:
        if column not in df.columns:
            errors.append(f"Missing column: {column}")

    if errors:
        return errors

    if df["product_id"].duplicated().any():
        errors.append("Duplicate product IDs found")

    if df["product_name"].isna().any():
        errors.append("Missing product names found")

    if df["price"].isna().any():
        errors.append("Missing prices found")

    if (pd.to_numeric(df["price"], errors="coerce") < 0).any():
        errors.append("Negative prices found")

    return errors
  
