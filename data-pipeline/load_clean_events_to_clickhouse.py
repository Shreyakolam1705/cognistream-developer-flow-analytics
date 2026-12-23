"""Load GitHub and IDE rows from clean_events.csv into ClickHouse.

Sources already in the table are skipped, so running it again
does not create duplicates.
"""
import csv
import json
import subprocess
from collections import Counter
from pathlib import Path

CSV_PATH = Path(__file__).parent / "data" / "clean_events.csv"
CONTAINER = "cognistream-clickhouse"
TABLE = "cognistream.events"


def run_query(query, data=None):
    """Run a query with clickhouse-client inside the Docker container."""
    command = ["docker", "exec", "-i", CONTAINER,
               "clickhouse-client", "--query", query]
    result = subprocess.run(command, input=data, capture_output=True,
                            text=True, encoding="utf-8")
    if result.returncode != 0:
        raise SystemExit(f"ClickHouse error: {result.stderr}")
    return result.stdout


def to_row(record):
    """Convert one CSV record to the table format."""
    return {
        "event_id": record["event_id"],
        "source": record["source"],
        "developer_id": record["developer_id"],
        "event_type": record["event_type"],
        # 2026-12-07T09:26:00.000000+0000 -> 2026-12-07 09:26:00
        "event_time": record["event_time"][:19].replace("T", " "),
        "duration_seconds": int(float(record["duration_seconds"] or 0)),
        "details": record["details"],
    }


def main():
    loaded = set(run_query(f"SELECT DISTINCT source FROM {TABLE}").split())

    with open(CSV_PATH, newline="", encoding="utf-8") as file:
        rows = [to_row(r) for r in csv.DictReader(file)
                if r["source"] not in loaded]

    if rows:
        data = "\n".join(json.dumps(row) for row in rows)
        run_query(f"INSERT INTO {TABLE} FORMAT JSONEachRow", data)

    counts = Counter(row["source"] for row in rows)
    print(f"Already in table (skipped): {sorted(loaded)}")
    print(f"Inserted now: {dict(counts)}")
    print(run_query(
        f"SELECT source, count() FROM {TABLE} GROUP BY source ORDER BY source"))
    print("Total:", run_query(f"SELECT count() FROM {TABLE}").strip())


if __name__ == "__main__":
    main()