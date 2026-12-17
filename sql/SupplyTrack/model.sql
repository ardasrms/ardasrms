-- PostgreSQL 16 | SupplyTrack | Sentetik veri
BEGIN;
CREATE SCHEMA afs_supplytrack;
SET LOCAL search_path TO afs_supplytrack,pg_catalog;
CREATE TABLE category(id int PRIMARY KEY,label text UNIQUE NOT NULL);
CREATE TABLE sku(id int PRIMARY KEY,cat int NOT NULL REFERENCES category, stock int NOT NULL CHECK(stock>=0), buffer int NOT NULL CHECK(buffer>=0));
CREATE TABLE sales(item int REFERENCES sku,day date,qty int NOT NULL CHECK(qty>=0),PRIMARY KEY(item,day));
CREATE TABLE inbound(id int PRIMARY KEY,item int NOT NULL REFERENCES sku,due date NOT NULL,qty int NOT NULL CHECK(qty>0));
INSERT INTO category VALUES(1,'Ses'),(2,'Enerji'),(3,'Ekran'),(4,'Kablo'),(5,'Bellek');
INSERT INTO sku SELECT i,1+i%5,i%90,12 FROM generate_series(1,300)i;
INSERT INTO sales SELECT id,date '2026-11-01'+j,(id*j%17)+cat FROM sku CROSS JOIN generate_series(0,29)j;
INSERT INTO inbound SELECT id,id,date '2026-12-01'+id%14,20 FROM sku;
CREATE VIEW detail AS
WITH demand AS (
 SELECT item,day,avg(qty) OVER(PARTITION BY item ORDER BY day ROWS BETWEEN 13 PRECEDING AND CURRENT ROW) AS rate FROM sales
), arrivals AS (
 SELECT item,sum(qty) AS units FROM inbound WHERE due BETWEEN date '2026-12-01' AND date '2026-12-07' GROUP BY item
)
SELECT s.*,ceil(rate*7) AS forecast,greatest(0,ceil(rate*7)+buffer-stock-coalesce(units,0)) AS need
FROM sku s JOIN demand ON item=id LEFT JOIN arrivals USING(item) WHERE day=date '2026-11-30';
CREATE VIEW report AS
SELECT label AS grup,sum(forecast) AS talep,sum(need) AS siparis,count(*) FILTER(WHERE need>0) AS acik_sku
FROM detail d JOIN category c ON c.id=d.cat GROUP BY label ORDER BY siparis DESC;
DO $$ BEGIN
 IF ((select count(*) from detail)=300 and (select min(need) from detail)>=0) IS NOT TRUE OR NOT EXISTS(SELECT FROM report) THEN
 RAISE EXCEPTION 'Kontrol başarısız'; END IF;
END $$;
SELECT * FROM report;

COMMIT;
