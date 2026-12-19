
from datetime import datetime
from pathlib import Path

from airflow import DAG
from airflow.providers.standard.operators.bash import BashOperator

# Locate the project directories
PROJECT_ROOT = Path(__file__).resolve().parents[2]
MOCK_API_DIR = PROJECT_ROOT / "data-pipeline" / "mock_apis"

# Define the daily extraction workflow
with DAG(
    dag_id="cognistream_daily_extraction",
    description="Daily extraction of GitHub, IDE, and Slack mock events",
    start_date=datetime(2026, 12, 18),
    schedule="@daily",
    catchup=False,
    tags=["cognistream", "data-extraction"],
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

    # Execute tasks sequentially
    github_extraction >> ide_extraction >> slack_extraction
