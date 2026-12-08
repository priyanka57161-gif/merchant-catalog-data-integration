import pandas as pd

REQUIRED_COLUMNS = [
    "product_id",
    "product_name",
    "price",
    "category"
]


def validate_catalog(df):
    errors = []

    for column in REQUIRED_COLUMNS:
        if column not in df.columns:
            errors.append(f"Missing column: {column}")

    if errors:
        return errors

    if df["product_id"].isna().any():
        errors.append("Missing product IDs found")

    if df["product_id"].duplicated().any():
        errors.append("Duplicate product IDs found")

    if df["product_name"].isna().any() or (
        df["product_name"].astype(str).str.strip() == ""
    ).any():
        errors.append("Missing product names found")

    prices = pd.to_numeric(df["price"], errors="coerce")

    if prices.isna().any():
        errors.append("Invalid or missing prices found")

    if (prices < 0).any():
        errors.append("Negative prices found")

    if df["category"].isna().any():
        errors.append("Missing categories found")

    return errors
    
