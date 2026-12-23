# CogniStream Data Pipeline

This directory contains mock API generators and sample event datasets for the CogniStream Developer Flow-State & Cognitive Load Analytics project.

## Directory Structure

data-pipeline/
|-- data/
|   |-- github_events.json
|   |-- ide_events.json
|   `-- slack_events.json
|-- mock_apis/
|   |-- mock_github.py
|   |-- mock_ide.py
|   `-- mock_slack.py
`-- README.md

## Requirements

- Python 3.8 or later
- No external Python packages are required for the mock generators.

## Running the Mock Generators

Run these commands from the repository root directory.

### 1. GitHub Events

```powershell
python data-pipeline/mock_apis/mock_github.py
```

Generates 300 synthetic GitHub events, including:
- 150 commit events
- 150 pull request events

Output: `data-pipeline/data/github_events.json`

### 2. IDE Activity Events

```powershell
python data-pipeline/mock_apis/mock_ide.py
```

Generates 300 synthetic IDE activity events with:
- Developer ID
- Application name
- Activity duration in seconds
- Timestamp

Output: `data-pipeline/data/ide_events.json`

### 3. Slack Events

```powershell
python data-pipeline/mock_apis/mock_slack.py
```

Generates synthetic Slack events, including messages, CI alerts, deployment alerts, and mentions.

Output: `data-pipeline/data/slack_events.json`

## Event Data Fields

| Dataset | Fields |
|---|---|
| GitHub | event_id, developer_id, repo, event_type, timestamp |
| IDE | event_id, developer_id, app, duration_seconds, timestamp |
| Slack | event_id, source, user, event_type, channel, timestamp |

## Notes

- All datasets contain synthetic data for development and testing.
- Developer IDs are shared across the GitHub and IDE datasets to support cross-source analytics.
- Timestamps use ISO 8601 format.
- IDE events are ActivityWatch-style synthetic records, not direct ActivityWatch API exports.
- These datasets will support future event normalization, context-switching analysis, and flow-state estimation.



## Airflow Daily Extraction DAG

The `cognistream_daily_extraction` DAG automates the daily execution of all three mock event extraction scripts using Apache Airflow.

### Schedule
- Runs daily using `@daily`.
- Catchup is disabled.

### Tasks and Execution Order

The DAG executes three tasks sequentially:

1. **github_extraction** – Runs `mock_github.py` to generate GitHub events.
2. **ide_extraction** – Runs `mock_ide.py` to generate IDE activity events.
3. **slack_extraction** – Runs `mock_slack.py` to generate Slack events.

### DAG File

`data-pipeline/dags/extraction_dag.py`

### DAG ID

`cognistream_daily_extraction`



## Event Cleaning and Unification (Polars)

The `clean_events.py` script uses Polars to clean and combine GitHub, IDE, and Slack event data.

### How to Run

From the project root directory, execute:

```bash
python data-pipeline/clean_events.py
```

### Cleaning Operations

- Removes duplicate events using `event_id`.
- Drops records with missing developer IDs or timestamps.
- Converts timestamps into datetime values.
- Maps Slack `user` to `developer_id`.
- Sets GitHub and Slack `duration_seconds` to 0.
- Assigns `ide_activity` as the IDE event type.
- Stores additional source-specific fields in the `details` JSON text column.

### Output

The cleaned and unified dataset is saved to:

`data-pipeline/data/clean_events.csv`

The output contains seven columns:

`event_id`, `source`, `developer_id`, `event_type`, `event_time`, `duration_seconds`, `details`

Latest test result: **880 events** (300 GitHub, 300 IDE, 280 Slack).


## Flow-State Analysis

Implemented `flow_analysis.py` using Polars to identify potential developer flow sessions from cleaned IDE activity data.

### Detection Logic
- Reads `data/clean_events.csv`.
- Filters IDE activity events.
- Groups events by developer and date.
- Combines consecutive events when the gap is 5 minutes or less.
- Calculates session duration.
- Identifies potential flow sessions lasting 90 minutes or longer.

### Output
The analysis generates `data/flow_metrics.csv` with:
- Developer ID
- Session date and ID
- Session start and end times
- Event count
- Session duration
- Potential flow indicator

### Current Results
- IDE events analysed: 300
- Total sessions detected: 201
- Potential flow sessions: 1
- Minimum flow duration: 90 minutes
- Maximum allowed event gap: 5 minutes

**Note:** Flow sessions are estimates based on IDE activity patterns and do not directly measure a developer's cognitive state.


## Validation

CogniStream includes a validation script and automated tests to verify the cleaned event data.

### 1. Run Event Validation

From the project root, execute:

```bash
python data-pipeline/validate_events.py
```

The validation script checks:
- Total number of rows.
- Number of events per source (GitHub, IDE, Slack).
- Null count for every column.
- Duplicate event IDs.
- Minimum and maximum event timestamps.

### 2. Run Automated Tests

Execute:

```bash
python -m pytest data-pipeline/tests/test_clean_events.py -v
```

The automated tests verify:
- Total row count is 880.
- No null values exist in `developer_id`.
- Exactly four unique developer IDs exist.

### Validation Results

All three automated tests passed successfully.


## Airflow DAG flow

The `cognistream_daily_extraction` DAG runs daily using the `@daily` schedule.

The workflow executes these four tasks sequentially:

1. `github_extraction` – Generates GitHub mock events.
2. `ide_extraction` – Generates IDE activity events.
3. `slack_extraction` – Generates Slack events.
4. `clean_events` – Cleans and combines all extracted events into `data/clean_events.csv`.

The cleaning task runs only after all three extraction tasks complete successfully.

**Expected output:** 880 unified event records (300 GitHub, 300 IDE, and 280 Slack).