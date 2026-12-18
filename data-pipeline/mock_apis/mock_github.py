
import json
import random
from datetime import datetime, timedelta
from pathlib import Path

random.seed(42)

DEVELOPERS = ["dev_asha", "dev_ravi", "dev_meera", "dev_kiran"]

REPOSITORIES = [
    "cognistream-backend",
    "cognistream-frontend",
    "cognistream-data-pipeline",
]

EVENT_TYPES = ["commit", "pull_request"]


def generate_events(count=300):
    """Generate synthetic GitHub commit and pull request events."""

    start = datetime(2026, 12, 7, 9, 0, 0)
    events = []

    for i in range(count):
        day_offset = random.randint(0, 6)
        minute_offset = random.randint(0, 540)

        timestamp = start + timedelta(
            days=day_offset,
            minutes=minute_offset,
        )

        events.append({
            "event_id": f"github_{i + 1:04d}",
            "developer_id": random.choice(DEVELOPERS),
            "repo": random.choice(REPOSITORIES),
            "event_type": EVENT_TYPES[i % len(EVENT_TYPES)],
            "timestamp": timestamp.isoformat(),
        })

    events.sort(key=lambda event: event["timestamp"])
    return events


def main():
    output_file = (
        Path(__file__).resolve().parents[1]
        / "data"
        / "github_events.json"
    )

    output_file.parent.mkdir(parents=True, exist_ok=True)

    events = generate_events()

    with open(output_file, "w", encoding="utf-8") as file:
        json.dump(events, file, indent=2)

    commit_count = sum(
        event["event_type"] == "commit" for event in events
    )
    pull_request_count = sum(
        event["event_type"] == "pull_request" for event in events
    )

    print(f"Generated {len(events)} GitHub events.")
    print(f"Commits: {commit_count}")
    print(f"Pull requests: {pull_request_count}")
    print(f"Saved to: {output_file}")


if __name__ == "__main__":
    main()
