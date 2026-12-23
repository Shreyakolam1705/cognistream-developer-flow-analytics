
from datetime import datetime
from pathlib import Path

from airflow import DAG
from airflow.providers.standard.operators.bash import BashOperator


# Locate the project directories
PROJECT_ROOT = Path(__file__).resolve().parents[2]

MOCK_API_DIR = PROJECT_ROOT / "data-pipeline" / "mock_apis"
CLEAN_SCRIPT = PROJECT_ROOT / "data-pipeline" / "clean_events.py"


# Define the daily extraction and cleaning workflow
with DAG(
    dag_id="cognistream_daily_extraction",
    description="Daily extraction and cleaning of GitHub, IDE, and Slack events",
    start_date=datetime(2026, 12, 18),
    schedule="@daily",
    catchup=False,
    tags=["cognistream", "data-extraction", "data-cleaning"],
) as dag:

    github_extraction = BashOperator(
        task_id="github_extraction",
        bash_command=f"python {MOCK_API_DIR / 'mock_github.py'}",
    )

    ide_extraction = BashOperator(
        task_id="ide_extraction",
        bash_command=f"python {MOCK_API_DIR / 'mock_ide.py'}",
    )

    slack_extraction = BashOperator(
        task_id="slack_extraction",
        bash_command=f"python {MOCK_API_DIR / 'mock_slack.py'}",
    )

    clean_events = BashOperator(
        task_id="clean_events",
        bash_command=f"python {CLEAN_SCRIPT}",
    )

    # Execute all four tasks sequentially
    github_extraction >> ide_extraction >> slack_extraction >> clean_events
