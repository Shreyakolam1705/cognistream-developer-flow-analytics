"""Load mock Slack events into the ClickHouse events table (Week 2).

Uses `docker exec` + clickhouse-client, so no password or open HTTP access is needed.
"""
import json
import subprocess

CONTAINER = "cognistream-clickhouse"
SLACK_FILE = "data-pipeline/data/slack_events.json"


def run(query, data=None):
    command = ["docker", "exec", "-i", CONTAINER, "clickhouse-client", "--query", query]
    result = subprocess.run(command, input=data, capture_output=True)
    if result.returncode != 0:
        raise RuntimeError(result.stderr.decode("utf-8", errors="replace"))
    return result.stdout.decode("utf-8").strip()


def main():
    already = int(run("SELECT count() FROM cognistream.events WHERE source = 'slack'"))
    if already > 0:
        print(f"Slack rows already loaded: {already}. Nothing to do.")
        return

    with open(SLACK_FILE, encoding="utf-8") as f:
        events = json.load(f)

    rows = []
    for e in events:
        rows.append(json.dumps({
            "event_id": e["event_id"],
            "source": "slack",
            "developer_id": e["user"],
            "event_type": e["event_type"],
            "event_time": e["timestamp"].replace("T", " "),
            "duration_seconds": 0,
            "details": e.get("channel", ""),
        }))

    run("INSERT INTO cognistream.events FORMAT JSONEachRow",
        "\n".join(rows).encode("utf-8"))
    print(f"Loaded {len(rows)} Slack events.")

    total = run("SELECT count() FROM cognistream.events WHERE source = 'slack'")
    print(f"Slack rows now in ClickHouse: {total}")


if __name__ == "__main__":
    main()