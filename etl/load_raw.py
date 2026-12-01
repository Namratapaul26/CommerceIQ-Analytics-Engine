from pathlib import Path
import pandas as pd
from sqlalchemy import text
from db_connection import engine
import traceback

# ==========================================================
# Project Paths
# ==========================================================

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATA_FOLDER = PROJECT_ROOT / "data" / "raw"

# ==========================================================
# CSV -> PostgreSQL Table Mapping
# ==========================================================

FILES = {
    "indian_customers.csv": "customers",
    "indian_orders.csv": "orders",
    "indian_order_items.csv": "order_items",
    "indian_order_payments.csv": "order_payments",
    "indian_order_reviews.csv": "order_reviews",
    "indian_products.csv": "products",
    "indian_sellers.csv": "sellers",
    "indian_geolocation.csv": "geolocation",
    "indian_product_category_translation.csv": "product_category_translation"
}

print("=" * 80)
print("LOADING RAW DATA INTO POSTGRESQL")
print("=" * 80)

for csv_file, table_name in FILES.items():

    print("\n" + "=" * 80)
    print(f"Processing : {csv_file}")
    print("=" * 80)

    file_path = DATA_FOLDER / csv_file

    if not file_path.exists():
        print(f"❌ File not found : {file_path}")
        continue

    try:

        # ======================================================
        # Read CSV
        # ======================================================

        df = pd.read_csv(file_path)

        print(f"Rows    : {len(df):,}")
        print(f"Columns : {len(df.columns)}")

        # ======================================================
        # Fix Timestamp Columns
        # ======================================================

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

                df[col] = pd.to_datetime(
                    df[col],
                    errors="coerce"
                )

        # ======================================================
        # Remove Duplicate Review IDs
        # ======================================================

        if table_name == "order_reviews":

            before = len(df)

            df = df.drop_duplicates(
                subset=["review_id"],
                keep="first"
            )

            removed = before - len(df)

            print(f"Duplicate Review IDs Removed : {removed}")

        # ======================================================
        # Truncate Table
        # ======================================================

        with engine.begin() as conn:
            conn.execute(
                text(f"TRUNCATE TABLE raw.{table_name};")
            )

        # ======================================================
        # Load into PostgreSQL
        # ======================================================

        df.to_sql(
            name=table_name,
            con=engine,
            schema="raw",
            if_exists="append",
            index=False,
            chunksize=1000
        )

        print(f"✅ Loaded raw.{table_name}")

    except Exception:

        print("\n" + "#" * 80)
        print(f"FAILED TABLE : raw.{table_name}")
        print("#" * 80)

        traceback.print_exc()

        print("\nContinuing with next table...\n")

        continue

print("\n" + "=" * 80)
print("RAW DATA LOADING COMPLETED")
print("=" * 80)