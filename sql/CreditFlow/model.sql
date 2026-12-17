-- PostgreSQL 16 | CreditFlow | Sentetik veri
BEGIN;
CREATE SCHEMA afs_creditflow;
SET LOCAL search_path TO afs_creditflow,pg_catalog;
CREATE TABLE product(id int PRIMARY KEY, label text UNIQUE NOT NULL);
CREATE TABLE document(id int PRIMARY KEY, label text UNIQUE NOT NULL);
CREATE TABLE requirement(product_id int REFERENCES product, doc int REFERENCES document, PRIMARY KEY(product_id,doc));
CREATE TABLE application(id int PRIMARY KEY, product_id int NOT NULL REFERENCES product);
CREATE TABLE submission(app int REFERENCES application, doc int REFERENCES document, rev int CHECK(rev>0), valid boolean NOT NULL, PRIMARY KEY(app,doc,rev));
INSERT INTO product VALUES(1,'Konut'),(2,'İhtiyaç');
INSERT INTO document VALUES(1,'Kimlik'),(2,'Gelir'),(3,'Adres'),(4,'Tapu'),(5,'Form');
INSERT INTO requirement SELECT p.id,d.id FROM product p CROSS JOIN document d WHERE p.id=1 OR d.id<>4;
INSERT INTO application SELECT i,1+i%2 FROM generate_series(1,1200)i;
INSERT INTO submission SELECT a.id,doc,1,(a.id+doc)%13<>0 FROM application a JOIN requirement USING(product_id) WHERE a.id%(doc+3)<>1 OR doc=4 AND a.id%3=0;
INSERT INTO submission SELECT app,doc,2,true FROM submission WHERE NOT valid AND app%5=0;
CREATE INDEX latest_doc ON submission(app,doc,rev DESC) INCLUDE(valid);
CREATE VIEW detail AS
WITH latest AS (
 SELECT DISTINCT ON(app,doc) * FROM submission ORDER BY app,doc,rev DESC
)
SELECT a.id, d.label, coalesce(l.valid,false) AS ok
FROM application a JOIN requirement r USING(product_id)
JOIN document d ON d.id=r.doc
LEFT JOIN latest l ON l.app=a.id AND l.doc=r.doc;
CREATE VIEW report AS
SELECT label AS belge, count(*) AS gerekli,
 count(*) FILTER(WHERE NOT ok) AS eksik,
 round(100*avg(ok::int),1) AS tamam_pct
FROM detail GROUP BY label ORDER BY eksik DESC,belge;
DO $$ BEGIN
 IF ((select count(*) from detail)=5400) IS NOT TRUE OR NOT EXISTS(SELECT FROM report) THEN
 RAISE EXCEPTION 'Kontrol başarısız'; END IF;
END $$;
SELECT * FROM report;

COMMIT;
