from database.schema import *
from sqlalchemy.schema import CreateTable, CreateIndex
from sqlalchemy.dialects import postgresql, sqlite
from pathlib import Path
import sqlite3

out = Path("database")
view = """CREATE VIEW analysis_fact AS SELECT h.id,h.user_id,h.created,h.favorite,p.risk,n.body,c.name AS category,s.url,m.name AS model
FROM analysis_history h JOIN predictions p ON h.prediction_id=p.id JOIN news n ON p.news_id=n.id
JOIN categories c ON c.id=n.category_id JOIN news_sources s ON s.id=n.source_id JOIN models m ON m.id=p.model_id;"""
for typ in (postgresql, sqlite):
    dia = typ.dialect()
    sql = "\n".join(
        str(q.compile(dialect=dia)) + ";"
        for t in meta.sorted_tables
        for q in [CreateTable(t)] + [CreateIndex(ix) for ix in t.indexes]
    )
    sql += "\n" + view + "\n"
    if dia.name == "postgresql":
        sql += """CREATE FUNCTION log_vote() RETURNS trigger LANGUAGE plpgsql AS $$ BEGIN
 INSERT INTO system_logs(event,created) VALUES('vote',CURRENT_TIMESTAMP::text); RETURN NEW; END; $$;
 CREATE TRIGGER log_feedback AFTER INSERT ON feedback FOR EACH ROW EXECUTE FUNCTION log_vote();
 CREATE PROCEDURE purge_logs(cutoff text) LANGUAGE SQL AS $$ DELETE FROM system_logs WHERE created < cutoff; $$;"""
    else:
        sql += "CREATE TRIGGER log_feedback AFTER INSERT ON feedback BEGIN INSERT INTO system_logs(event,created) VALUES('vote',datetime('now')); END;"
    (out / (dia.name + ".sql")).write_text(sql)
    if dia.name == "sqlite":
        db = sqlite3.connect(":memory:")
        db.executescript(sql)
(out / "view.sql").write_text(view)
(out / "sample.sql").write_text(
    "INSERT INTO news_sources(url) VALUES ('https://science.nasa.gov/earth/facts/');\nINSERT INTO system_logs(event,created) VALUES('demo','2026-12-15');"
)
queries = [
    "SELECT count(*) FROM analysis_fact",
    "SELECT avg(risk) FROM analysis_fact",
    "SELECT count(*) FROM analysis_fact WHERE risk>=0.5",
    "SELECT avg(CASE WHEN risk>=0.5 THEN 1.0 ELSE 0 END) FROM analysis_fact",
    "SELECT id,risk FROM analysis_fact ORDER BY abs(risk-0.5) LIMIT 10",
    "SELECT id,length(body) FROM analysis_fact ORDER BY length(body) DESC LIMIT 10",
    "SELECT count(*) FROM analysis_fact WHERE favorite",
    "SELECT count(DISTINCT user_id) FROM analysis_fact",
    "SELECT rating,count(*) FROM feedback GROUP BY rating",
    "SELECT analysis_id,count(*) FROM chat_history GROUP BY analysis_id",
    "SELECT url,count(*) FROM evidence GROUP BY url",
    "SELECT analysis_id,count(*) FROM reports GROUP BY analysis_id",
    "SELECT event,count(*) FROM system_logs GROUP BY event",
    "SELECT model_id,count(*) FROM model_metrics GROUP BY model_id",
    "SELECT user_id,max(created) FROM analysis_fact GROUP BY user_id",
]
for col in ["user_id", "category", "model", "url", "substr(created,1,10)"]:
    for expr in ["count(*)", "avg(risk)", "avg(length(body))"]:
        queries.append(
            f"SELECT {col}, {expr} AS value FROM analysis_fact GROUP BY {col} ORDER BY value DESC"
        )
for q in queries:
    db.execute(q)
(out / "analysis.sql").write_text(
    "\n".join("-- Q%02d\n%s;" % (i, q) for i, q in enumerate(queries, 1))
)
(out / "dictionary.md").write_text(
    "|Tablo|Alan|Tür|Kural|\n|---|---|---|---|\n"
    + "\n".join(
        f"|{t.name}|{c.name}|{c.type}|"
        + (
            "PK"
            if c.primary_key
            else ", ".join(f.target_fullname for f in c.foreign_keys) or "NOT NULL"
        )
        + "|"
        for t in meta.sorted_tables
        for c in t.columns
    )
)
print(len(queries), "SQL OK")
