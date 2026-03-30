CREATE TABLE raw_table
(
    inserted_at DateTime,
    raw_json String
)
ENGINE = ReplacingMergeTree()
ORDER BY inserted_at;

CREATE TABLE people
(
    craft String,
    name String,
    _inserted_at DateTime
)
ENGINE = ReplacingMergeTree()
ORDER BY (name, _inserted_at);

CREATE MATERIALIZED VIEW mv_people
TO people
AS
SELECT
    JSONExtractString(person, 'craft') AS craft,
    JSONExtractString(person, 'name') AS name,
    inserted_at AS _inserted_at
FROM raw_table
ARRAY JOIN JSONExtractArrayRaw(raw_json, 'people') AS person;
