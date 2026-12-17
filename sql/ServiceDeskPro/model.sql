-- PostgreSQL 16 | ServiceDesk Pro | Sentetik veri
BEGIN;
CREATE SCHEMA afs_servicedeskpro;
SET LOCAL search_path TO afs_servicedeskpro,pg_catalog;
CREATE TABLE team(id int PRIMARY KEY,label text UNIQUE NOT NULL);
CREATE TABLE sla(priority int PRIMARY KEY, minutes int NOT NULL CHECK(minutes>0));
CREATE TABLE ticket(id int PRIMARY KEY,team_id int NOT NULL REFERENCES team, p int NOT NULL REFERENCES sla, opened timestamp NOT NULL);
CREATE TABLE reply(ticket_id int REFERENCES ticket, sent timestamp, PRIMARY KEY(ticket_id,sent));
INSERT INTO team VALUES(1,'Ödeme'),(2,'Ağ'),(3,'Erişim'),(4,'Donanım'),(5,'Yazılım');
INSERT INTO sla VALUES(1,30),(2,90),(3,240);
INSERT INTO ticket SELECT i,1+i%5,1+i%3,timestamp '2026-11-01'+i*interval '10 minutes' FROM generate_series(1,4000)i;
INSERT INTO reply SELECT id,opened+(id%89*team_id+j)*interval '1 minute' FROM ticket CROSS JOIN generate_series(1,2)j WHERE id%37<>0;
CREATE VIEW detail AS
WITH waits AS (
 SELECT t.id,team_id,p,min(sent) IS NULL AS pending,
 extract(epoch FROM coalesce(min(sent),timestamp '2026-12-01 12:00')-opened)/60 AS elapsed
 FROM ticket t LEFT JOIN reply ON ticket_id=t.id GROUP BY t.id
)
SELECT waits.*,elapsed>minutes AS breach FROM waits JOIN sla ON priority=p;
CREATE VIEW report AS
SELECT label AS ekip,count(*) AS talep,round(avg(breach::int)*100,1) AS ihlal_pct,
 percentile_cont(0.90) WITHIN GROUP(ORDER BY elapsed) FILTER(WHERE NOT pending) AS p90_dk
FROM detail d JOIN team t ON t.id=d.team_id GROUP BY label ORDER BY ihlal_pct DESC;
DO $$ BEGIN
 IF ((select count(*) from detail where pending)=108) IS NOT TRUE OR NOT EXISTS(SELECT FROM report) THEN
 RAISE EXCEPTION 'Kontrol başarısız'; END IF;
END $$;
SELECT * FROM report;

COMMIT;
