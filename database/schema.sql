-- CogniStream unified developer activity event schema

CREATE TABLE IF NOT EXISTS developer_events
(
    event_id UUID,
    developer_id String,
    source LowCardinality(String),
    event_type LowCardinality(String),
    event_timestamp DateTime64(3, 'UTC'),
    project_id String,
    activity_category LowCardinality(String),
    metadata String,
    ingested_at DateTime64(3, 'UTC') DEFAULT now64(3)
)
ENGINE = MergeTree()
PARTITION BY toYYYYMM(event_timestamp)
ORDER BY (developer_id, event_timestamp, event_id);
