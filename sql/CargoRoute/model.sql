-- PostgreSQL 16 | CargoRoute | Sentetik veri
BEGIN;
CREATE SCHEMA afs_cargoroute;
SET LOCAL search_path TO afs_cargoroute,pg_catalog;
CREATE TABLE route(id int PRIMARY KEY,label text UNIQUE NOT NULL,target int NOT NULL CHECK(target>0));
CREATE TABLE shipment(id int PRIMARY KEY,duration int NOT NULL CHECK(duration>0));
CREATE TABLE assignment(parcel int REFERENCES shipment,rev int CHECK(rev>0),route_id int NOT NULL REFERENCES route,PRIMARY KEY(parcel,rev));
INSERT INTO route SELECT i,'R-0'||i,45+i*10 FROM generate_series(1,7)i;
INSERT INTO shipment SELECT i,30+i%110 FROM generate_series(1,3500)i;
INSERT INTO assignment SELECT id,1,1+id%7 FROM shipment;
INSERT INTO assignment SELECT id,2,1+(id+3)%7 FROM shipment WHERE id%4=0;
CREATE INDEX final_route ON assignment(parcel,rev DESC) INCLUDE(route_id);
CREATE VIEW detail AS
WITH versions AS (
 SELECT *,row_number() OVER(PARTITION BY parcel ORDER BY rev DESC) AS rn FROM assignment
)
SELECT parcel,label,rev,duration-target AS delta FROM versions v
JOIN route r ON r.id=v.route_id JOIN shipment s ON s.id=v.parcel WHERE rn=1;
CREATE VIEW report AS
WITH rates AS (
 SELECT label AS rota,count(*) AS paket,round(100*avg((delta>0)::int),1) AS gec_pct,
 count(*) FILTER(WHERE rev>1) AS yeni_rota FROM detail GROUP BY label
)
SELECT *,rank() OVER(ORDER BY gec_pct DESC) AS sira FROM rates ORDER BY sira,rota;
DO $$ BEGIN
 IF ((select count(*) from detail where rev=2)=875) IS NOT TRUE OR NOT EXISTS(SELECT FROM report) THEN
 RAISE EXCEPTION 'Kontrol başarısız'; END IF;
END $$;
SELECT * FROM report;

COMMIT;
