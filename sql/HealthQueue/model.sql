-- PostgreSQL 16 | HealthQueue | Sentetik veri
BEGIN;
CREATE SCHEMA afs_healthqueue;
SET LOCAL search_path TO afs_healthqueue,pg_catalog;
CREATE TABLE clinic(id int PRIMARY KEY,label text UNIQUE NOT NULL);
CREATE TABLE queue(id int PRIMARY KEY,clinic_id int NOT NULL REFERENCES clinic,joined timestamp NOT NULL);
CREATE TABLE offer(request int PRIMARY KEY REFERENCES queue, batch int NOT NULL CHECK(batch>0));
INSERT INTO clinic VALUES(1,'Göz'),(2,'Dahiliye'),(3,'KBB'),(4,'Cildiye'),(5,'Ortopedi');
INSERT INTO queue SELECT i,1+(i*i+i/7)%5,timestamp '2026-11-01'+(i/3)*interval '1 hour' FROM generate_series(1,623)i;
CREATE INDEX fifo ON queue(clinic_id,joined,id);
CREATE PROCEDURE invite(n int,b int) LANGUAGE plpgsql AS $$
BEGIN
 LOCK TABLE offer IN SHARE ROW EXCLUSIVE MODE;
 INSERT INTO offer
 SELECT id,b FROM (
 SELECT q.id,row_number() OVER(PARTITION BY clinic_id ORDER BY joined,id) AS pos
 FROM queue q WHERE NOT EXISTS(SELECT 1 FROM offer WHERE request=q.id)
 ) ranked WHERE pos<=n;
END $$;
CALL invite(5,1);
CREATE VIEW detail AS
SELECT q.*,batch,row_number() OVER(PARTITION BY clinic_id,batch IS NULL ORDER BY joined,id) AS pos
FROM queue q LEFT JOIN offer ON request=q.id;
CREATE VIEW report AS
SELECT label AS klinik,count(batch) AS teklif,count(*) FILTER(WHERE batch IS NULL) AS bekleyen,
 min(d.id) FILTER(WHERE batch IS NULL AND pos=1) AS siradaki
FROM detail d JOIN clinic c ON c.id=d.clinic_id GROUP BY label ORDER BY bekleyen DESC,klinik;
DO $$ BEGIN
 IF ((select count(*) from offer)=25) IS NOT TRUE OR NOT EXISTS(SELECT FROM report) THEN
 RAISE EXCEPTION 'Kontrol başarısız'; END IF;
END $$;
SELECT * FROM report;

COMMIT;
