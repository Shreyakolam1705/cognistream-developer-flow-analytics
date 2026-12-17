# CogniStream — System Architecture

## 1. Project Overview

CogniStream is a developer flow-state and cognitive load analytics platform. It analyzes engineering activity events to identify uninterrupted work periods, context switching, and potential workflow interruptions.

## 2. Technology Stack

- **Python:** Backend processing and analytics
- **Apache Airflow:** Scheduled data ingestion
- **ClickHouse:** Event storage and analytical queries
- **Polars:** Data cleaning and transformation
- **FastAPI:** Backend API
- **React:** Frontend dashboard
- **Tremor:** Analytics visualizations

## 3. System Workflow

1. Collect developer activity events from mock GitHub, Slack, Jira, and IDE sources.
2. Schedule ingestion workflows using Apache Airflow.
3. Clean and normalize events using Python and Polars.
4. Store processed events in ClickHouse.
5. Calculate flow-state and context-switching metrics.
6. Expose analytics through FastAPI.
7. Display insights through a React and Tremor dashboard.

## 4. Main Modules

### Data Ingestion
Collects activity events from different engineering tools.

### Data Processing
Cleans, validates, deduplicates, and normalizes events.

### Flow-State Analytics
Identifies uninterrupted coding periods using configurable rules.

### Context-Switching Analytics
Analyzes transitions between activity categories and potential interruptions.

### API Layer
Provides processed analytics to the frontend.

### Dashboard
Displays flow duration, interruptions, context switching, and friction indicators.

## 5. Important Measurement Note

Flow state and cognitive load cannot be directly measured from activity logs. CogniStream uses transparent, rule-based indicators as estimates. Correlation between events and interruptions does not establish causation.

## 6. Privacy Considerations

- Use synthetic data during initial development.
- Avoid collecting keystrokes or message contents.
- Prefer aggregated analytics.
- Protect credentials and sensitive configuration using environment variables.