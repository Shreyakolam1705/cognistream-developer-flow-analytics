
import json
import random
from datetime import datetime, timedelta
from pathlib import Path

random.seed(43)

DEVELOPERS = ["dev_asha", "dev_ravi", "dev_meera", "dev_kiran"]

IDE_APPS = [
    "Visual Studio Code",
    "PyCharm",
    "IntelliJ IDEA",
    "Visual Studio",
]

def generate_events(count=300):
    """Generate synthetic ActivityWatch-style IDE activity events."""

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
            "event_id": f"ide_{i + 1:04d}",
            "developer_id": random.choice(DEVELOPERS),
            "app": random.choice(IDE_APPS),
            "duration_seconds": random.randint(30, 1800),
            "timestamp": timestamp.isoformat(),
        })

    events.sort(key=lambda event: event["timestamp"])
    return events


def main():
    output_file = (
        Path(__file__).resolve().parents[1]
        / "data"
        / "ide_events.json"
    )

    output_file.parent.mkdir(parents=True, exist_ok=True)

    events = generate_events()

    with open(output_file, "w", encoding="utf-8") as file:
        json.dump(events, file, indent=2)

    print(f"Generated {len(events)} IDE events.")
    print(
        "Total tracked duration: "
        f"{sum(event['duration_seconds'] for event in events)} seconds"
    )
    print(f"Saved to: {output_file}")


if __name__ == "__main__":
    main()
