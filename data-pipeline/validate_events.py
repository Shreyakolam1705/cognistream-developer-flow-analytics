from pathlib import Path
import polars as pl

# Project data directory
DATA_DIR = Path(__file__).resolve().parent / "data"
INPUT_FILE = DATA_DIR / "clean_events.csv"

def main():
    print("Starting CogniStream event validation...")

    # Check whether the input file exists
    if not INPUT_FILE.exists():
        raise FileNotFoundError(f"Input file not found: {INPUT_FILE}")

    # Read cleaned event data
    df = pl.read_csv(INPUT_FILE)

    print("\n1. Total row count:")
    print(df.height)

    print("\n2. Row count per source:")
    print(
        df.group_by("source")
        .len()
        .sort("source")
    )

    print("\n3. Null count for each column:")
    print(df.null_count())

    print("\n4. Number of duplicate event_id values:")
    duplicate_count = df.height - df["event_id"].n_unique()
    print(duplicate_count)

    print("\n5. Minimum and maximum event_time:")
    print("Minimum:", df["event_time"].min())
    print("Maximum:", df["event_time"].max())

    event_times = df.with_columns(
        pl.col("event_time")
        .str.to_datetime(strict=False)
        .alias("event_time")
    )

    print("Minimum:", event_times["event_time"].min())
    print("Maximum:", event_times["event_time"].max())

    print("\nEvent validation completed successfully!")


if __name__ == "__main__":
    main()
