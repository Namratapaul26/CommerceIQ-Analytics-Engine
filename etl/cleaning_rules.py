import pandas as pd


def remove_duplicates(df):

    return df.drop_duplicates()


def clean_text_columns(df):

    for col in df.select_dtypes(include="object").columns:

        df[col] = (
            df[col]
            .astype(str)
            .str.strip()
        )

    return df


def fill_missing_values(df):

    for col in df.columns:

        if df[col].dtype == "object":

            df[col] = df[col].fillna("Unknown")

        else:

            df[col] = df[col].fillna(0)

    return df