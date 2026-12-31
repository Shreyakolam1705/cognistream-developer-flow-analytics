-- Flow blocks: 90+ minutes of IDE activity on one day.
-- A block ends at a Slack event or at an idle gap of more than 60 minutes.
-- The 60-minute limit is an assumption chosen for sparse mock data.
SELECT developer_id, day, block_no, part, count() AS ide_events,
       dateDiff('minute', min(event_time), max(end_time)) AS minutes,
       max(if(gap > 60, 0, gap)) AS biggest_gap_min
FROM (
    SELECT developer_id, day, block_no, event_time, end_time, gap,
           sum(if(gap > 60, 1, 0)) OVER (PARTITION BY developer_id, day, block_no
               ORDER BY event_time ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW) AS part
    FROM (
        SELECT developer_id, day, block_no, event_time, end_time,
               if(row_number() OVER (PARTITION BY developer_id, day, block_no ORDER BY event_time) = 1, 0,
                  dateDiff('minute',
                      lagInFrame(end_time) OVER (PARTITION BY developer_id, day, block_no ORDER BY event_time
                          ROWS BETWEEN UNBOUNDED PRECEDING AND UNBOUNDED FOLLOWING),
                      event_time)) AS gap
        FROM (
            SELECT developer_id, source, event_time, toDate(event_time) AS day,
                   addSeconds(event_time, toUInt32(ifNull(duration_seconds, 0))) AS end_time,
                   countIf(source = 'slack') OVER (PARTITION BY developer_id, toDate(event_time)
                       ORDER BY event_time ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW) AS block_no
            FROM cognistream.events
            WHERE source IN ('ide', 'slack')
        )
        WHERE source = 'ide'
    )
)
-- a gap over 60 minutes starts a new part and is not counted inside it
GROUP BY developer_id, day, block_no, part
HAVING minutes >= 90
ORDER BY minutes DESC
