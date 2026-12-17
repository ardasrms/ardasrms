-- PostgreSQL 16 | CardControl | Sentetik veri
BEGIN;
CREATE SCHEMA afs_cardcontrol;
SET LOCAL search_path TO afs_cardcontrol,pg_catalog;
CREATE TABLE card(id int PRIMARY KEY);
CREATE TABLE channel(id int PRIMARY KEY, label text UNIQUE NOT NULL);
CREATE TABLE change_log(id int PRIMARY KEY, card_id int NOT NULL REFERENCES card, channel_id int NOT NULL REFERENCES channel, enabled boolean NOT NULL);
INSERT INTO card SELECT generate_series(1,10000);
INSERT INTO channel VALUES(1,'İnternet'),(2,'Yurt dışı'),(3,'Temassız'),(4,'ATM'),(5,'Mobil');
INSERT INTO change_log SELECT i,1+i%10000,1+(i/10000)%5,i%17>(i/10000)%5+1 FROM generate_series(1,2000000)i;
ANALYZE change_log;
EXPLAIN (ANALYZE,BUFFERS) SELECT id,channel_id,enabled FROM change_log WHERE card_id=4821 ORDER BY id DESC LIMIT 20;
CREATE INDEX recent ON change_log(card_id,id DESC) INCLUDE(channel_id,enabled);
EXPLAIN (ANALYZE,BUFFERS) SELECT id,channel_id,enabled FROM change_log WHERE card_id=4821 ORDER BY id DESC LIMIT 20;
CREATE VIEW detail AS
SELECT channel_id, enabled, count(*) AS n FROM change_log GROUP BY channel_id,enabled;
CREATE VIEW report AS
SELECT label AS kanal, sum(n) AS olay, sum(n) FILTER(WHERE NOT enabled) AS kapatma
FROM detail JOIN channel ON id=channel_id GROUP BY label ORDER BY kapatma DESC;
DO $$ BEGIN
 IF ((select sum(n) from detail)=2000000) IS NOT TRUE OR NOT EXISTS(SELECT FROM report) THEN
 RAISE EXCEPTION 'Kontrol başarısız'; END IF;
END $$;
SELECT * FROM report;

COMMIT;
