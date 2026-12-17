-- PostgreSQL 16 | TalentBridge | Sentetik veri
BEGIN;
CREATE SCHEMA afs_talentbridge;
SET LOCAL search_path TO afs_talentbridge,pg_catalog;
CREATE TABLE candidate(id int PRIMARY KEY);
CREATE TABLE stage(id int PRIMARY KEY,label text UNIQUE NOT NULL);
CREATE TABLE movement(person int REFERENCES candidate,step int REFERENCES stage, entered timestamp NOT NULL,PRIMARY KEY(person,step), UNIQUE(person,entered));
INSERT INTO candidate SELECT generate_series(1,1600);
INSERT INTO stage VALUES(1,'Başvuru'),(2,'Ön görüşme'),(3,'Teknik'),(4,'Panel'),(5,'Teklif'),(6,'Kapanış');
INSERT INTO movement SELECT c.id,s.id,timestamp '2026-01-01'+(c.id%91)*interval '1 day'+(ARRAY[0,12,48,120,144,192])[s.id]*(1+c.id%5*0.25)*interval '1 hour' FROM candidate c JOIN stage s ON s.id<=1+c.id%6;
CREATE VIEW detail AS
WITH events AS (
 SELECT *,lead(entered) OVER(PARTITION BY person ORDER BY entered) AS next_at FROM movement
)
SELECT *,extract(epoch FROM next_at-entered)/3600 AS hours FROM events;
CREATE VIEW report AS
SELECT label AS asama,count(*) AS giris,percentile_cont(0.5) WITHIN GROUP(ORDER BY hours) AS medyan_sa,
 round(100.0*count(hours)/count(*),1) AS gecis_pct
FROM detail JOIN stage ON id=step WHERE step<6 GROUP BY id,label ORDER BY id;
DO $$ BEGIN
 IF ((select count(*) from detail where hours is null)=1600) IS NOT TRUE OR NOT EXISTS(SELECT FROM report) THEN
 RAISE EXCEPTION 'Kontrol başarısız'; END IF;
END $$;
SELECT * FROM report;

COMMIT;
