-- PostgreSQL 16 | RefundX | Sentetik veri
BEGIN;
CREATE SCHEMA afs_refundx;
SET LOCAL search_path TO afs_refundx,pg_catalog;
CREATE TABLE buyer(id int PRIMARY KEY);
CREATE TABLE orders(id int PRIMARY KEY,buyer_id int NOT NULL REFERENCES buyer, day date NOT NULL);
CREATE TABLE product(id int PRIMARY KEY,label text UNIQUE NOT NULL);
CREATE TABLE line_item(ord int REFERENCES orders, sku int REFERENCES product, amount numeric(12,2) NOT NULL CHECK(amount>0), PRIMARY KEY(ord,sku));
CREATE TABLE refund(ord int,sku int,paid numeric(12,2) NOT NULL CHECK(paid>0),PRIMARY KEY(ord,sku), FOREIGN KEY(ord,sku) REFERENCES line_item);
INSERT INTO buyer SELECT generate_series(1,800);
INSERT INTO product VALUES(1,'Kulaklık'),(2,'Kablo'),(3,'Adaptör'),(4,'Kılıf'),(5,'Hoparlör'),(6,'Pil'),(7,'Şarj cihazı');
INSERT INTO orders SELECT id*100+j,id,date '2026-01-01'+(id*17+j*41)%330 FROM buyer CROSS JOIN LATERAL generate_series(1,1+id%12)j;
INSERT INTO line_item SELECT o.id,p.id,100*p.id+o.id%43 FROM orders o CROSS JOIN product p WHERE (p.id+o.id)%7<2 OR (p.id=3 AND o.id%4=0);
CREATE FUNCTION guard_amount() RETURNS trigger LANGUAGE plpgsql AS $$
BEGIN
 IF NEW.paid>(SELECT amount FROM line_item WHERE ord=NEW.ord AND sku=NEW.sku) THEN RAISE EXCEPTION 'İade tutarı aşıldı'; END IF;
 RETURN NEW;
END $$;
CREATE TRIGGER refund_check BEFORE INSERT OR UPDATE ON refund FOR EACH ROW EXECUTE FUNCTION guard_amount();
INSERT INTO refund SELECT ord,sku,amount*0.5 FROM line_item WHERE (ord+sku)%11=0;
CREATE VIEW retained AS SELECT ord,sku,amount-coalesce(paid,0) AS net FROM line_item LEFT JOIN refund USING(ord,sku);
CREATE VIEW detail AS
WITH base AS (
 SELECT buyer_id,date '2026-12-01'-max(day) AS r,count(DISTINCT ord) AS f,sum(net) AS m
 FROM orders JOIN retained ON ord=id WHERE net>0 GROUP BY buyer_id
), scores AS (
 SELECT *,1+least(4,floor(5*percent_rank() OVER(ORDER BY r DESC))) AS rs,
 1+least(4,floor(5*percent_rank() OVER(ORDER BY f))) AS fs,
 1+least(4,floor(5*percent_rank() OVER(ORDER BY m))) AS ms FROM base
)
SELECT *, CASE WHEN rs+fs+ms>=13 THEN 'Yıldız' WHEN rs+fs+ms>=10 THEN 'Sadık'
 WHEN rs+fs+ms>=7 THEN 'Gelişen' WHEN rs+fs+ms>=5 THEN 'Riskli' ELSE 'Uyuyan' END AS segment FROM scores;
CREATE VIEW report AS
SELECT segment,count(*) AS musteri,sum(m) AS net_tl,round(avg(r)) AS son_alim_gun
FROM detail GROUP BY segment ORDER BY net_tl DESC;
DO $$ BEGIN
 IF ((select sum(m) from detail)=(select sum(net) from retained)) IS NOT TRUE OR NOT EXISTS(SELECT FROM report) THEN
 RAISE EXCEPTION 'Kontrol başarısız'; END IF;
END $$;
SELECT * FROM report;
WITH pairs AS (
 SELECT a.sku AS x,b.sku AS y,count(*) AS n FROM retained a JOIN retained b USING(ord)
 WHERE a.sku<>b.sku AND a.net>0 AND b.net>0 GROUP BY a.sku,b.sku
), freq AS (SELECT sku,count(*) AS n FROM retained WHERE net>0 GROUP BY sku),
 total AS (SELECT count(DISTINCT ord) AS n FROM retained WHERE net>0)
SELECT px.label AS urun,py.label AS eslikci,p.n AS sepet,
 round(p.n*100.0/t.n,2) AS destek_pct, round(p.n*100.0/a.n,2) AS guven_pct,
 round(p.n*t.n::numeric/(a.n*b.n),3) AS lift
FROM pairs p JOIN freq a ON a.sku=x JOIN freq b ON b.sku=y
JOIN product px ON px.id=x JOIN product py ON py.id=y CROSS JOIN total t
ORDER BY lift DESC,urun,eslikci;
COMMIT;
