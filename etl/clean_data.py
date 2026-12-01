from pathlib import Path
import pandas as pd
from cleaning_rules import (
    remove_duplicates,
    clean_text_columns,
    fill_missing_values,
)

# ----------------------------
# Project Paths
# ----------------------------

PROJECT_ROOT = Path(__file__).resolve().parent.parent

RAW_FOLDER = PROJECT_ROOT / "data" / "raw"
PROCESSED_FOLDER = PROJECT_ROOT / "data" / "processed"

PROCESSED_FOLDER.mkdir(exist_ok=True)

# ----------------------------
# Files
# ----------------------------

FILES = [
    "indian_customers.csv",
    "indian_orders.csv",
    "indian_order_items.csv",
    "indian_order_payments.csv",
    "indian_order_reviews.csv",
    "indian_products.csv",
    "indian_sellers.csv",
    "indian_geolocation.csv",
    "indian_product_category_translation.csv",
]

print("=" * 70)
print("STARTING DATA CLEANING")
print("=" * 70)

for file in FILES:

    print(f"\nCleaning {file}")

    df = pd.read_csv(RAW_FOLDER / file)

    original_rows = len(df)

    # -----------------------------------
    # Remove duplicates
    # -----------------------------------

    df = remove_duplicates(df)

    # -----------------------------------
    # Clean text columns
    # -----------------------------------

    df = clean_text_columns(df)

    # -----------------------------------
    # Fill missing values
    # -----------------------------------

    df = fill_missing_values(df)

    # -----------------------------------
    # Fix Dates
    # -----------------------------------

    for col in df.columns:

        if "date" in col.lower() or "timestamp" in col.lower():

            df[col] = (
                df[col]
                .astype(str)
                .str.replace(
                    r'(\d{4}-\d{2}-\d{2})(\d{2}:)',
                    r'\1 \2',
                    regex=True
                )
            )

            df[col] = pd.to_datetime(df[col], errors="coerce")

    # -----------------------------------
    # Fix Boolean Columns
    # -----------------------------------

    bool_columns = [
        "verified_purchase",
        "customer_support_contacted",
        "return_requested",
        "express_delivery",
        "emi",
        "fraud_flag",
        "weekend_payment",
        "returnable",
        "cash_on_delivery",
        "verified_seller",
        "serviceable"
    ]

    for col in bool_columns:

        if col in df.columns:

            df[col] = (
                df[col]
                .replace({
                    "Yes": True,
                    "No": False,
                    "TRUE": True,
                    "FALSE": False,
                    "yes": True,
                    "no": False
                })
            )

    # -----------------------------------
    # Save cleaned file
    # -----------------------------------

    df.to_csv(
        PROCESSED_FOLDER / file,
        index=False
    )

    print(f"Original Rows : {original_rows}")
    print(f"Final Rows    : {len(df)}")
    print(f"Saved -> {PROCESSED_FOLDER / file}")

print("\nDATA CLEANING COMPLETED")