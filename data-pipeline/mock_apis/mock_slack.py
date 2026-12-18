import json
import random
from datetime import datetime, timedelta
from pathlib import Path

random.seed(42)

DEVELOPERS = ["dev_asha", "dev_ravi", "dev_meera", "dev_kiran"]
CHAT_CHANNELS = ["#general", "#backend", "#frontend"]
EVENT_TYPES = ["message", "ci_alert", "deploy_alert", "mention"]
WEIGHTS = [0.5, 0.2, 0.1, 0.2]


def generate_events(days=7, per_day=40):
    """Create fake Slack events between 09:00 and 18:00 for each day."""
    start = datetime(2026, 12, 7, 9, 0, 0)
    events = []
    for d in range(days):
        day_start = start + timedelta(days=d)
        for i in range(per_day):
            ts = day_start + timedelta(minutes=random.randint(0, 540))
            event_type = random.choices(EVENT_TYPES, weights=WEIGHTS)[0]
            if event_type in ("ci_alert", "deploy_alert"):
                channel = "#ci-alerts"
            else:
                channel = random.choice(CHAT_CHANNELS)
            events.append({
                "event_id": f"slack_{d}_{i}",
                "source": "slack",
                "user": random.choice(DEVELOPERS),
                "event_type": event_type,
                "channel": channel,
                "timestamp": ts.isoformat(),
            })
    events.sort(key=lambda e: e["timestamp"])
    return events


def main():
    out_file = Path(__file__).resolve().parents[1] / "data" / "slack_events.json"
    out_file.parent.mkdir(parents=True, exist_ok=True)
    events = generate_events()
    with open(out_file, "w") as f:
        json.dump(events, f, indent=2)
    print(f"Saved {len(events)} Slack events to {out_file}")


if __name__ == "__main__":
    main()
