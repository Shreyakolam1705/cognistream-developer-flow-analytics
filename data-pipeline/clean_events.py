import json
from pathlib import Path
import polars as pl

# Project data directory
DATA_DIR = Path(__file__).resolve().parent / "data"

OUTPUT_FILE = DATA_DIR / "clean_events.csv"

def load_and_clean(file_name, source, developer_column="developer_id",
                   default_event_type=None):

    file_path = DATA_DIR / file_name

    # Read JSON data using Polars
    df = pl.read_json(file_path)

    # Map source-specific developer column to developer_id
    if developer_column != "developer_id":
        df = df.rename({developer_column: "developer_id"})

    # Remove rows with missing or blank developer IDs and timestamps
    df = df.filter(
        pl.col("developer_id").is_not_null()
        & (pl.col("developer_id").cast(pl.String).str.strip_chars() != "")
        & pl.col("timestamp").is_not_null()
        & (pl.col("timestamp").cast(pl.String).str.strip_chars() != "")
    )

    # Remove duplicate event IDs, keeping the first occurrence
    df = df.unique(
        subset=["event_id"],
        keep="first",
        maintain_order=True
    )

    # Convert timestamp strings to datetime
    df = df.with_columns(
        pl.col("timestamp")
        .cast(pl.String)
        .str.to_datetime(strict=False, time_zone="UTC")
        .alias("event_time")
    )

    # Remove rows where timestamp conversion failed
    df = df.filter(pl.col("event_time").is_not_null())

    # Add event_type if the source does not provide it
    if "event_type" not in df.columns:
        df = df.with_columns(
            pl.lit(default_event_type).alias("event_type")
        )

    # GitHub and Slack have no duration field
    if "duration_seconds" not in df.columns:
        df = df.with_columns(
            pl.lit(0, dtype=pl.Int64).alias("duration_seconds")
        )
    else:
        df = df.with_columns(
            pl.col("duration_seconds")
            .cast(pl.Int64, strict=False)
            .fill_null(0)
        )

    # Collect additional fields as JSON text
    standard_columns = {
        "event_id",
        "developer_id",
        "event_type",
        "timestamp",
        "event_time",
        "duration_seconds",
        "source",
        "user"
    }

    extra_columns = [
        column for column in df.columns
        if column not in standard_columns
    ]

    if extra_columns:
        extra_records = df.select(extra_columns).to_dicts()
        details = [
            json.dumps(record, ensure_ascii=False, default=str)
            for record in extra_records
        ]
    else:
        details = ["{}"] * df.height

    df = df.with_columns(
        pl.Series("details", details, dtype=pl.String)
    )

    # Add the standardized source name
    df = df.with_columns(
        pl.lit(source).alias("source")
    )

    # Return exactly the required columns
    return df.select([
        "event_id",
        "source",
        "developer_id",
        "event_type",
        "event_time",
        "duration_seconds",
        "details"
    ])


def main():

    print("Starting CogniStream event cleaning...")

    github_df = load_and_clean(
        "github_events.json",
        "github"
    )

    ide_df = load_and_clean(
        "ide_events.json",
        "ide",
        default_event_type="ide_activity"
    )

    slack_df = load_and_clean(
        "slack_events.json",
        "slack",
        developer_column="user"
    )

    # Combine all three sources into one table
    clean_df = pl.concat(
        [github_df, ide_df, slack_df],
        how="vertical"
    )

    # Save the unified dataset
    clean_df.write_csv(OUTPUT_FILE)

    print("\nEvent cleaning completed successfully!")
    print(f"GitHub rows: {github_df.height}")
    print(f"IDE rows: {ide_df.height}")
    print(f"Slack rows: {slack_df.height}")
    print(f"Total cleaned rows: {clean_df.height}")
    print(f"Output file: {OUTPUT_FILE}")

    print("\nFinal columns:")
    print(clean_df.columns)

if __name__ == "__main__":
    main()
