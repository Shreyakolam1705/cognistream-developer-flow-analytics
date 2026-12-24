# CogniStream: Developer Flow-State and Cognitive Load Analytics

## Problem
Developer productivity is often measured by lines of code or tickets closed. These show output, but not the friction that blocks deep, focused work.

## Solution
CogniStream analyses mock developer event logs (GitHub, Slack, IDE activity) to find uninterrupted flow blocks and the context-switching tax caused by interruptions.

## Architecture
Mock APIs (Python) -> Apache Airflow -> Polars (cleaning) -> ClickHouse -> FastAPI -> React + Tremor.js dashboard

## Tools
Python, Apache Airflow, Polars, ClickHouse, FastAPI, React, Tremor.js

## Team
- Shreya Kolam (Team Lead): mock Slack data, ClickHouse, flow-state logic, React + Tremor dashboard, documentation, integration
- Prakash Naik: mock GitHub and IDE data, Airflow, Polars, FastAPI

## Progress

### Week 1 (done)
- Mock data scripts
- Airflow daily DAG
- React + Tremor dashboard setup

### Week 2 (done)
- Polars cleaning and unification of events
- ClickHouse 24.8 running in Docker
- 880 mock events loaded (GitHub 300, IDE 300, Slack 280)
- Schema check documented in `docs/clickhouse-setup.md`
- Dashboard with 4 cards, an area chart and a bar chart (mock data)
- Cleaning step added to the Airflow DAG (on branch `Prakash`, merge pending)

### Next
- Week 3: flow-state logic (90+ minute blocks) and context-switching charts
- Week 4: FastAPI layer and dashboard polish

## Run the dashboard
    cd frontend
    npm install
    npm run dev

Then open http://localhost:5173

## Data
All data in this project is mock data.