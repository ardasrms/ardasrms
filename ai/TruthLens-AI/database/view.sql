CREATE VIEW analysis_fact AS SELECT h.id,h.user_id,h.created,h.favorite,p.risk,n.body,c.name AS category,s.url,m.name AS model
FROM analysis_history h JOIN predictions p ON h.prediction_id=p.id JOIN news n ON p.news_id=n.id
JOIN categories c ON c.id=n.category_id JOIN news_sources s ON s.id=n.source_id JOIN models m ON m.id=p.model_id;