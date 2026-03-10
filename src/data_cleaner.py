import pandas as pd

def clean_data(df):

    log = []

    # Standardize column names
    df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_")
    log.append("Standardized column names")

    # Remove duplicates
    before = len(df)
    df = df.drop_duplicates()
    removed = before - len(df)

    log.append(f"Removed {removed} duplicate rows")

    # Convert age to numeric
    if "age" in df.columns:
        df["age"] = pd.to_numeric(df["age"], errors="coerce")
        df["age"] = df["age"].fillna(df["age"].median())
        log.append("Cleaned Age column")

    # Convert salary to numeric
    if "salary" in df.columns:
        df["salary"] = pd.to_numeric(df["salary"], errors="coerce")
        df["salary"] = df["salary"].fillna(df["salary"].mean())
        log.append("Cleaned Salary column")

    # Parse join date
    if "join_date" in df.columns:
        df["join_date"] = pd.to_datetime(df["join_date"], errors="coerce")
        log.append("Parsed Join Date column")

    return df, log