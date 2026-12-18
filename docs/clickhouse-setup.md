# ClickHouse Setup Notes (CogniStream)

Owner: Shreya Kolam | Branch: shreya | Week 2 task

## 1. What ClickHouse is for
ClickHouse is a columnar OLAP database. In CogniStream it stores all developer
event logs (GitHub, Slack, IDE) so we can run fast time-series queries, for
example "show all events of developer X between 9am and 12pm".

## 2. Why ClickHouse (and not a normal database)
- Columnar storage: reads only the columns a query needs.
- Very fast for large volumes of timestamped events.
- Good compression for event logs.
- Built for aggregation queries (count, sum, group by time).

## 3. Planned setup
- Run ClickHouse locally in a lightweight way (no heavy services running together).
- Check laptop RAM before starting (Day 5).
- Connect with the ClickHouse client and run a first test query.

## 4. Planned event table design
One unified table for all sources:

| Column | Type | Meaning |
|---|---|---|
| event_id | String | Unique event id |
| source | LowCardinality(String) | github / slack / ide |
| developer_id | String | Who did the event |
| event_type | LowCardinality(String) | commit, message, coding, etc. |
| event_time | DateTime | When it happened |
| duration_seconds | UInt32 | Length of the event (IDE) |
| details | String | Extra info as JSON text |

## 5. Time-series optimisation (Week 2 goal)
- ENGINE = MergeTree
- PARTITION BY toYYYYMM(event_time)
- ORDER BY (developer_id, event_time)

Reason: most queries filter by developer and time range, so sorting by these
two columns makes those queries fast.

## 6. Work plan
- Day 5: start ClickHouse and run the first query.
- Day 6: finalise sql/schema.sql.
- Day 7: create tables and load slack_events.json.
- Day 8: verify data with sql/queries.sql.
- Day 9: optimise partition and sort key.


## 7. Setup proof (Day 5, 18 Dec 2026)
ClickHouse 24.8.14.39 is running in Docker with a 1 GB memory limit
(my laptop has only 3.7 GB RAM).

Start command:
```
docker run -d --name cognistream-clickhouse -p 8123:8123 -p 9000:9000 --memory=1g --ulimit nofile=262144:262144 clickhouse/clickhouse-server:24.8
```

First test queries:
```
docker exec cognistream-clickhouse clickhouse-client --query "SELECT version()"
docker exec cognistream-clickhouse clickhouse-client --query "SELECT now()"
```

Result: version 24.8.14.39 returned, container status "Up", ports 8123 (HTTP)
and 9000 (native client) open.

Daily use:
- Stop to free RAM: `docker stop cognistream-clickhouse`
- Start again: `docker start cognistream-clickhouse`

Note: the container has no password and runs only on my laptop. No secrets are
stored in the repo.