
"""
CogniStream - Mock GitHub API Generator

Purpose:
    Simulate GitHub API activity for synthetic developers.
    Generate realistic GitHub events.
    Normalize events into the unified CogniStream schema.
    Save raw and normalized events as JSON files.

Supported events:
    - PushEvent
    - PullRequestEvent
    - IssuesEvent
    - PullRequestReviewEvent
"""

import json
import random
import uuid

from pathlib import Path
from datetime import datetime, timedelta, timezone


# ============================================================
# CONFIGURATION
# ============================================================

PROJECT_ID = "cognistream"
REPOSITORY = "project-team/cognistream"

DEVELOPER_COUNT = 5
EVENT_COUNT = 50

EVENT_TYPES = [
    "PushEvent",
    "PullRequestEvent",
    "IssuesEvent",
    "PullRequestReviewEvent"
]

COMMIT_MESSAGES = [
    "Fix API response handling",
    "Improve error handling",
    "Add database integration",
    "Update dashboard components",
    "Refactor ingestion pipeline",
    "Fix authentication bug",
    "Improve application performance"
]

ISSUE_TITLES = [
    "Fix dashboard loading issue",
    "Review dashboard metrics",
    "Improve API documentation",
    "Resolve database connection error",
    "Add developer activity tracking"
]

PULL_REQUEST_TITLES = [
    "Improve ingestion pipeline",
    "Add analytics functionality",
    "Fix backend API issues",
    "Update frontend dashboard",
    "Optimize database queries"
]

# Project root directory.
PROJECT_ROOT = Path(__file__).resolve().parents[2]

# Output file locations.
RAW_OUTPUT_PATH = (
    PROJECT_ROOT / "data" / "mock" / "github_events.json"
)

NORMALIZED_OUTPUT_PATH = (
    PROJECT_ROOT / "data" / "mock" / "github_events_normalized.json"
)


# ============================================================
# DEVELOPER GENERATOR
# ============================================================

def generate_developers(developer_count):
    """
    Generate synthetic developer IDs automatically.

    Example:
        5 developers -> dev_001 to dev_005
        50 developers -> dev_001 to dev_050
    """

    if developer_count <= 0:
        raise ValueError(
            "Developer count must be greater than zero."
        )

    return [
        f"dev_{number:03d}"
        for number in range(1, developer_count + 1)
    ]


# ============================================================
# EVENT PAYLOAD GENERATOR
# ============================================================

def generate_event_payload(event_type, developer):
    """
    Generate realistic payloads based on GitHub event type.
    """

    if event_type == "PushEvent":

        commit_count = random.randint(1, 3)

        commits = []

        for _ in range(commit_count):
            commits.append({
                "sha": uuid.uuid4().hex,
                "message": random.choice(COMMIT_MESSAGES),
                "author": {
                    "name": developer
                }
            })

        return {
            "ref": "refs/heads/main",
            "size": commit_count,
            "distinct_size": commit_count,
            "commits": commits
        }

    elif event_type == "PullRequestEvent":

        action = random.choice([
            "opened",
            "closed",
            "synchronize"
        ])

        return {
            "action": action,
            "number": random.randint(1, 100),
            "pull_request": {
                "title": random.choice(PULL_REQUEST_TITLES),
                "state": (
                    "closed" if action == "closed" else "open"
                ),
                "merged": False
            }
        }

    elif event_type == "IssuesEvent":

        action = random.choice([
            "opened",
            "closed",
            "reopened"
        ])

        return {
            "action": action,
            "issue": {
                "number": random.randint(1, 100),
                "title": random.choice(ISSUE_TITLES),
                "state": (
                    "closed" if action == "closed" else "open"
                )
            }
        }

    elif event_type == "PullRequestReviewEvent":

        return {
            "action": "submitted",
            "review": {
                "state": random.choice([
                    "approved",
                    "changes_requested",
                    "commented"
                ])
            },
            "pull_request": {
                "number": random.randint(1, 100)
            }
        }

    return {}


# ============================================================
# MOCK GITHUB API
# ============================================================

def get_mock_github_events(event_count, developers):
    """
    Simulate a GitHub API response.

    Generates a balanced distribution of event types
    when enough events are requested.
    """

    if event_count < 0:
        raise ValueError(
            "Event count cannot be negative."
        )

    if not developers:
        raise ValueError(
            "At least one developer is required."
        )

    events = []

    # Use one reference time for a consistent seven-day window.
    current_time = datetime.now(timezone.utc)

    for index in range(event_count):

        developer = random.choice(developers)

        # Cycle through event types for balanced distribution.
        event_type = EVENT_TYPES[index % len(EVENT_TYPES)]

        random_seconds = random.randint(
            0, 7 * 24 * 60 * 60
        )

        event_time = (
            current_time - timedelta(seconds=random_seconds)
        )

        payload = generate_event_payload(
            event_type,
            developer
        )

        event = {
            "id": str(uuid.uuid4()),
            "type": event_type,

            "actor": {
                "login": developer
            },

            "repo": {
                "name": REPOSITORY
            },

            "created_at": event_time.isoformat(),

            "payload": payload
        }

        events.append(event)

    return events


# ============================================================
# NORMALIZE GITHUB EVENTS
# ============================================================

def normalize_github_event(event):
    """
    Convert a GitHub event into the unified CogniStream schema.
    """

    event_type = event["type"]

    category_mapping = {
        "PushEvent": "coding",
        "PullRequestEvent": "collaboration",
        "IssuesEvent": "issue_tracking",
        "PullRequestReviewEvent": "code_review"
    }

    normalized_event = {
        "event_id": event["id"],
        "developer_id": event["actor"]["login"],
        "source": "github",
        "event_type": event_type,
        "event_timestamp": event["created_at"],
        "project_id": PROJECT_ID,
        "activity_category": category_mapping.get(
            event_type,
            "other"
        ),
        "metadata": json.dumps(
            event["payload"],
            ensure_ascii=False
        ),
        "ingested_at": datetime.now(
            timezone.utc
        ).isoformat()
    }

    return normalized_event


# ============================================================
# SAVE EVENTS TO JSON
# ============================================================

def save_events(events, output_path):
    """
    Save events to a JSON file.
    """

    output_path.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    with output_path.open(
        "w",
        encoding="utf-8"
    ) as file:

        json.dump(
            events,
            file,
            indent=4,
            ensure_ascii=False
        )

    print(f"\nSaved {len(events)} events to:")
    print(output_path)


# ============================================================
# VALIDATE NORMALIZED EVENTS
# ============================================================

def validate_events(events, developers):
    """
    Check whether normalized events follow the unified schema.
    """

    required_fields = {
        "event_id",
        "developer_id",
        "source",
        "event_type",
        "event_timestamp",
        "project_id",
        "activity_category",
        "metadata",
        "ingested_at"
    }

    for index, event in enumerate(events):

        missing_fields = required_fields - event.keys()

        if missing_fields:
            raise ValueError(
                f"Event {index} is missing fields: "
                f"{missing_fields}"
            )

        if event["developer_id"] not in developers:
            raise ValueError(
                f"Event {index} has an unknown developer."
            )

        if event["source"] != "github":
            raise ValueError(
                f"Event {index} has an invalid source."
            )

        # Check that metadata is valid JSON.
        json.loads(event["metadata"])

        # Check timestamp validity.
        datetime.fromisoformat(
            event["event_timestamp"].replace("Z", "+00:00")
        )

    print("\nValidation successful!")
    print("All normalized events follow the unified schema.")


# ============================================================
# MAIN EXECUTION
# ============================================================

def main():

    print("Starting CogniStream Mock GitHub API...")

    # Generate developers.
    developers = generate_developers(
        DEVELOPER_COUNT
    )

    # Generate raw GitHub events.
    mock_events = get_mock_github_events(
        event_count=EVENT_COUNT,
        developers=developers
    )

    # Normalize all GitHub events.
    normalized_events = [
        normalize_github_event(event)
        for event in mock_events
    ]

    # Calculate event type distribution.
    event_distribution = {}

    for event in mock_events:

        event_type = event["type"]

        event_distribution[event_type] = (
            event_distribution.get(event_type, 0) + 1
        )

    print("\nMock GitHub API execution completed.")

    print(f"Project: {PROJECT_ID}")
    print(f"Developers: {len(developers)}")
    print(f"Events generated: {len(mock_events)}")

    print("\nGenerated developer IDs:")

    for developer in developers:
        print(developer)

    print("\nEvent type distribution:")

    for event_type, count in event_distribution.items():
        print(f"{event_type}: {count}")

    print("\nSample raw GitHub event:")
    print(mock_events[0] if mock_events else "No events generated.")

    print("\nSample normalized GitHub event:")
    print(
        normalized_events[0]
        if normalized_events
        else "No events generated."
    )

    # Validate normalized data.
    validate_events(
        normalized_events,
        developers
    )

    # Save raw and normalized events.
    save_events(
        mock_events,
        RAW_OUTPUT_PATH
    )

    save_events(
        normalized_events,
        NORMALIZED_OUTPUT_PATH
    )

    print("\nCogniStream GitHub ingestion completed successfully!")


if __name__ == "__main__":
    main()
