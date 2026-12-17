-- PostgreSQL 16 | CampusFlow | Sentetik veri
BEGIN;
CREATE SCHEMA afs_campusflow;
SET LOCAL search_path TO afs_campusflow,pg_catalog;
CREATE TABLE staging(id int PRIMARY KEY,person text,period text);
CREATE TABLE student(id int PRIMARY KEY);
CREATE TABLE activity(person_id int REFERENCES student,month date,PRIMARY KEY(person_id,month));
INSERT INTO staging SELECT row_number() OVER(), ' '||i||' ', ' 2026-'||lpad((1+i%9+j)::text,2,'0') FROM generate_series(1,1800)i CROSS JOIN generate_series(0,2)j WHERE j=0 OR (i*11+j*7)%23<5+i%9;
INSERT INTO staging VALUES(-1,NULL,'2026-13'),(-2,'x',''),(-3,' 1 ','2026-02');
CREATE VIEW clean AS
SELECT id,CASE WHEN trim(coalesce(person,'')) ~ '^[1-9][0-9]{0,7}$' THEN trim(person)::int END AS student_id,
 CASE WHEN trim(period) ~ '^2026-(0[1-9]|1[01])$' THEN (trim(period)||'-01')::date END AS month FROM staging;
CREATE VIEW rejects AS SELECT * FROM clean WHERE student_id IS NULL OR month IS NULL;
INSERT INTO student SELECT DISTINCT student_id FROM clean WHERE student_id IS NOT NULL AND month IS NOT NULL ON CONFLICT DO NOTHING;
INSERT INTO activity SELECT DISTINCT student_id,month FROM clean WHERE student_id IS NOT NULL AND month IS NOT NULL ON CONFLICT DO NOTHING;
CREATE VIEW detail AS
WITH cohorts AS (
 SELECT *,min(month) OVER(PARTITION BY person_id) AS first_month FROM activity
)
SELECT person_id,first_month,bool_or(month=first_month+interval '1 month') AS returned
FROM cohorts WHERE first_month<date '2026-11-01' GROUP BY person_id,first_month;
CREATE VIEW report AS
SELECT to_char(first_month,'YYYY-MM') AS kohort,count(*) AS ogrenci,
 round(avg(returned::int)*100,1) AS donus_pct,round(avg((NOT returned)::int)*100,1) AS donmeyen_pct
FROM detail GROUP BY first_month ORDER BY first_month;
DO $$ BEGIN
 IF ((select count(*) from rejects)=2 and (select count(*) from detail)=1800) IS NOT TRUE OR NOT EXISTS(SELECT FROM report) THEN
 RAISE EXCEPTION 'Kontrol başarısız'; END IF;
END $$;
SELECT * FROM report;

COMMIT;
