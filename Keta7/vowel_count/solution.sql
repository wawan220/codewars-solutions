-- # write your SQL statement here: you are given a table 'getcount' with column 'str', return a table with column 'str' and your result in a column named 'res'.
SELECT
    str,
    (
        LENGTH(str) -
        LENGTH(REPLACE(REPLACE(REPLACE(REPLACE(REPLACE(LOWER(str), 'a', ''), 'e', ''), 'i', ''), 'o', ''), 'u', ''))
    ) AS res
FROM
    getcount;