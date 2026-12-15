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
- Shreya Kolam (Team Lead): frontend, FastAPI, documentation, integration
- Prakash Naik: data engineering

## Status
Week 1 in progress.