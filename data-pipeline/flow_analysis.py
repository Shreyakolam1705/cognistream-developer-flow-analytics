
from pathlib import Path

import polars as pl


# Project data directory
DATA_DIR = Path(__file__).resolve().parent / "data"

INPUT_FILE = DATA_DIR / "clean_events.csv"
OUTPUT_FILE = DATA_DIR / "flow_metrics.csv"

# Flow detection settings
MAX_GAP_SECONDS = 300       # 5 minutes
MIN_FLOW_SECONDS = 90 * 60  # 90 minutes


def main():

    print("Starting CogniStream flow analysis...")

    # Read unified event data
    df = pl.read_csv(INPUT_FILE)

    # Keep only IDE events
    ide_df = df.filter(
        pl.col("source") == "ide"
    )

    # Convert event_time to datetime
    ide_df = ide_df.with_columns(
        pl.col("event_time")
        .str.to_datetime(time_zone="UTC")
        .alias("event_time")
    )

    # Calculate the end time of each IDE event
    ide_df = ide_df.with_columns(
        (
            pl.col("event_time")
            + pl.duration(seconds=pl.col("duration_seconds"))
        ).alias("event_end")
    )

    # Extract date for daily session grouping
    ide_df = ide_df.with_columns(
        pl.col("event_time").dt.date().alias("session_date")
    )

    # Group sessions by developer and date
    group_columns = ["developer_id", "session_date"]

    # Sort events chronologically
    ide_df = ide_df.sort(
        ["developer_id", "session_date", "event_time"]
    )

    # Find the previous event's end time
    ide_df = ide_df.with_columns(
        pl.col("event_end")
        .shift(1)
        .over(group_columns)
        .alias("previous_end")
    )

    # Calculate the gap between consecutive events
    ide_df = ide_df.with_columns(
        (
            pl.col("event_time") - pl.col("previous_end")
        )
        .dt.total_seconds()
        .alias("gap_seconds")
    )

    # Start a new session if the gap exceeds 5 minutes
    ide_df = ide_df.with_columns(
        (
            pl.col("gap_seconds").is_null()
            | (pl.col("gap_seconds") > MAX_GAP_SECONDS)
        )
        .cast(pl.Int64)
        .alias("new_session")
    )

    # Assign session numbers per developer and date
    ide_df = ide_df.with_columns(
        pl.col("new_session")
        .cum_sum()
        .over(group_columns)
        .alias("session_id")
    )

    # Combine events into sessions
    sessions = (
        ide_df.group_by(
            ["developer_id", "session_date", "session_id"]
        )
        .agg([
            pl.col("event_time").min().alias("session_start"),
            pl.col("event_end").max().alias("session_end"),
            pl.col("event_id").count().alias("event_count"),
        ])
        .with_columns(
            (
                pl.col("session_end") - pl.col("session_start")
            )
            .dt.total_seconds()
            .alias("session_duration_seconds")
        )
    )

    # Identify potential flow sessions (90 minutes or longer)
    sessions = sessions.with_columns(
        (
            pl.col("session_duration_seconds") >= MIN_FLOW_SECONDS
        ).alias("potential_flow")
    )

    # Sort and save session results
    sessions = sessions.sort(
        ["developer_id", "session_date", "session_start"]
    )

    sessions.write_csv(OUTPUT_FILE)

    # Calculate summary statistics
    total_sessions = sessions.height

    flow_sessions = sessions.filter(
        pl.col("potential_flow")
    )

    print("\nFlow analysis completed successfully!")
    print(f"IDE events analysed: {ide_df.height}")
    print(f"Total sessions: {total_sessions}")
    print(f"Potential flow sessions: {flow_sessions.height}")
    print(f"Minimum flow duration: {MIN_FLOW_SECONDS} seconds")
    print(f"Maximum allowed gap: {MAX_GAP_SECONDS} seconds")
    print(f"Output file: {OUTPUT_FILE}")

    # Developer-wise summary
    print("\nSessions by developer:")

    developer_summary = (
        sessions.group_by("developer_id")
        .agg([
            pl.len().alias("total_sessions"),
            pl.col("potential_flow")
            .sum()
            .alias("potential_flow_sessions"),
        ])
        .sort("developer_id")
    )

    print(developer_summary)


if __name__ == "__main__":
    main()
