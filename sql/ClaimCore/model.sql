-- PostgreSQL 16 | ClaimCore | Sentetik veri
BEGIN;
CREATE SCHEMA afs_claimcore;
SET LOCAL search_path TO afs_claimcore,pg_catalog;
CREATE TABLE policy(id int PRIMARY KEY);
CREATE TABLE district(id int PRIMARY KEY,label text UNIQUE NOT NULL);
CREATE TABLE claim(id int PRIMARY KEY, policy_id int NOT NULL REFERENCES policy, area int NOT NULL REFERENCES district, day date NOT NULL, cost numeric NOT NULL CHECK(cost>0));
INSERT INTO policy SELECT generate_series(1,500);
INSERT INTO district VALUES(1,'Çankaya'),(2,'Keçiören'),(3,'Mamak'),(4,'Sincan'),(5,'Altındağ');
INSERT INTO claim SELECT i,1+i%500,1+i%5,date '2026-01-01'+i%31+(i/500)*4,2000+i%2500 FROM generate_series(1,2000)i;
INSERT INTO claim SELECT id+2000,policy_id,area,day+1,cost*1.02 FROM claim WHERE id%(area+3)=1 OR id%19=0;
CREATE INDEX claim_match ON claim(policy_id,area,day,id);
CREATE VIEW detail AS
WITH history AS (
 SELECT *, lag(day) OVER w AS prev_day, lag(cost) OVER w AS prev_cost,
 lag(id) OVER w AS prev_id FROM claim
 WINDOW w AS (PARTITION BY policy_id,area ORDER BY day,id)
)
SELECT *, day-prev_day<=3 AND abs(cost-prev_cost)<=prev_cost*0.05 AS flag FROM history;
CREATE VIEW report AS
SELECT label AS ilce,count(*) AS ihbar,count(*) FILTER(WHERE flag) AS aday,
 sum(cost) FILTER(WHERE flag) AS aday_tl
FROM detail h JOIN district d ON d.id=h.area GROUP BY label ORDER BY aday DESC,ilce;
DO $$ BEGIN
 IF (exists(select 1 from detail where flag) and not exists(select 1 from detail where flag and prev_id is null)) IS NOT TRUE OR NOT EXISTS(SELECT FROM report) THEN
 RAISE EXCEPTION 'Kontrol başarısız'; END IF;
END $$;
SELECT * FROM report;

COMMIT;
