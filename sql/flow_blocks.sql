-- Flow blocks: IDE activity spanning 90+ minutes with no Slack event
-- Counted per developer per day. Idle gaps are not yet removed.
SELECT developer_id, day, block_no, count() AS ide_events,
       dateDiff('minute', min(event_time), max(addSeconds(event_time, toUInt32(ifNull(duration_seconds, 0))))) AS minutes
FROM (
    SELECT developer_id, source, event_time, duration_seconds, toDate(event_time) AS day,
           countIf(lower(source) = 'slack') OVER (
               PARTITION BY developer_id, toDate(event_time)
               ORDER BY event_time
               ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW) AS block_no
    FROM cognistream.events
    WHERE source IN ('ide', 'slack')
)
WHERE source = 'ide'
GROUP BY developer_id, day, block_no
HAVING minutes >= 90
ORDER BY minutes DESC;