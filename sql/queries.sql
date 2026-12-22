-- CogniStream: data checks on cognistream.events (Week 2, Day 8)

-- 1. Total events
SELECT count() AS total_events FROM cognistream.events;

-- 2. Events per developer
SELECT developer_id, count() AS events
FROM cognistream.events
GROUP BY developer_id
ORDER BY developer_id;

-- 3. Events per source
SELECT source, count() AS events
FROM cognistream.events
GROUP BY source
ORDER BY source;

-- 4. Time range of the data
SELECT min(event_time) AS first_event, max(event_time) AS last_event
FROM cognistream.events;

-- 5. Events per event type
SELECT event_type, count() AS events
FROM cognistream.events
GROUP BY event_type
ORDER BY events DESC;

-- 6. Events per hour of the day (all days together)
SELECT toHour(event_time) AS hour_of_day, count() AS events
FROM cognistream.events
GROUP BY hour_of_day
ORDER BY hour_of_day;

-- 7. Duplicate event_id check (should return no rows)
SELECT event_id, count() AS times
FROM cognistream.events
GROUP BY event_id
HAVING times > 1;