import pandas as pd


def remove_duplicates(df: pd.DataFrame) -> tuple[pd.DataFrame, int]:
    """
    Removes duplicate rows.
    Returns cleaned DataFrame and number of removed rows.
    """
    before = len(df)
    df = df.drop_duplicates()
    removed = before - len(df)
    return df, removed


def check_missing_values(df: pd.DataFrame) -> pd.Series:
    """
    Returns missing value count for each column.
    """
    return df.isnull().sum()


def trim_whitespace(df: pd.DataFrame) -> pd.DataFrame:
    """
    Removes leading/trailing spaces from all text columns.
    """
    text_columns = df.select_dtypes(include="object").columns

    for col in text_columns:
        df[col] = df[col].astype(str).str.strip()

    return df


def replace_empty_strings(df: pd.DataFrame) -> pd.DataFrame:
    """
    Converts empty strings into NULL values.
    """
    return df.replace("", pd.NA)


def validate_positive_numbers(df, columns):
    """
    Keeps only rows where selected numeric columns are >= 0.
    """
    for col in columns:
        df = df[df[col] >= 0]
    return df