-- Context switch: a Slack event that follows an IDE event
-- within 60 minutes, for the same developer on the same day.

-- 1) Switches per developer
SELECT developer_id, count() AS switches
FROM (
    SELECT developer_id, source, event_time,
           lagInFrame(source) OVER w AS prev_source,
           lagInFrame(addSeconds(event_time, toUInt32(ifNull(duration_seconds, 0)))) OVER w AS prev_end
    FROM cognistream.events
    WHERE source IN ('ide', 'slack')
    WINDOW w AS (PARTITION BY developer_id, toDate(event_time) ORDER BY event_time
                 ROWS BETWEEN UNBOUNDED PRECEDING AND UNBOUNDED FOLLOWING)
)
WHERE source = 'slack' AND prev_source = 'ide' AND dateDiff('minute', prev_end, event_time) <= 60
GROUP BY developer_id
ORDER BY switches DESC;

-- 2) Switches per hour of day
SELECT toHour(event_time) AS hour, count() AS switches
FROM (
    SELECT developer_id, source, event_time,
           lagInFrame(source) OVER w AS prev_source,
           lagInFrame(addSeconds(event_time, toUInt32(ifNull(duration_seconds, 0)))) OVER w AS prev_end
    FROM cognistream.events
    WHERE source IN ('ide', 'slack')
    WINDOW w AS (PARTITION BY developer_id, toDate(event_time) ORDER BY event_time
                 ROWS BETWEEN UNBOUNDED PRECEDING AND UNBOUNDED FOLLOWING)
)
WHERE source = 'slack' AND prev_source = 'ide' AND dateDiff('minute', prev_end, event_time) <= 60
GROUP BY hour
ORDER BY hour;