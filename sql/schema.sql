-- CogniStream: ClickHouse schema
-- Owner: Shreya Kolam | Branch: shreya
-- One unified table for GitHub, Slack and IDE events.

CREATE DATABASE IF NOT EXISTS cognistream;

CREATE TABLE IF NOT EXISTS cognistream.events
(
    event_id          String,
    source            LowCardinality(String),   -- github / slack / ide
    developer_id      String,
    event_type        LowCardinality(String),   -- commit, message, coding, etc.
    event_time        DateTime,
    duration_seconds  UInt32 DEFAULT 0,         -- used by IDE events
    details           String DEFAULT ''         -- extra info as JSON text
)
ENGINE = MergeTree
PARTITION BY toYYYYMM(event_time)
ORDER BY (developer_id, event_time);

-- Why this design:
-- 1. MergeTree is the standard ClickHouse engine for large event data.
-- 2. PARTITION BY month lets ClickHouse skip old months in time queries.
-- 3. ORDER BY (developer_id, event_time) makes "one developer, one time range"
--    queries fast, which is exactly what flow-state analysis needs.