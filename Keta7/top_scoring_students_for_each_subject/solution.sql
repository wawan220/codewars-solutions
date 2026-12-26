-- Substitute with your SQL

WITH RankedMarks AS (
    SELECT
        m.subject_id,
        m.student_id,
        s.student_name,
        m.mark_rate,
        DENSE_RANK() OVER (PARTITION BY m.subject_id ORDER BY m.mark_rate DESC) AS rank
    FROM
        marks m
    INNER JOIN
        students s ON m.student_id = s.student_id
)
SELECT
    ARRAY_AGG(r.student_name ORDER BY r.student_id ASC) AS student_names,
    s.subject_name,
    MAX(r.mark_rate) AS mark_rate
FROM
    RankedMarks r
INNER JOIN
    subjects s ON r.subject_id = s.subject_id
WHERE
    r.rank = 1
GROUP BY
    r.subject_id, s.subject_name
ORDER BY
    r.subject_id;