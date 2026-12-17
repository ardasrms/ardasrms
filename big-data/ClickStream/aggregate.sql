WITH events AS (SELECT id, pmod(id*id + id*205+floor(id/31), 17)%5 AS bucket,
pmod(id*205+floor(id/17), 997)+1+17*(pmod(id*id + id*205+floor(id/31), 17)%5) AS value FROM range(1000000))
SELECT bucket, COUNT(value) AS metric FROM events GROUP BY bucket ORDER BY bucket