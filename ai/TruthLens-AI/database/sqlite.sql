
CREATE TABLE categories (
	id INTEGER NOT NULL, 
	name VARCHAR(100) NOT NULL, 
	PRIMARY KEY (id), 
	UNIQUE (name)
)

;

CREATE TABLE models (
	id INTEGER NOT NULL, 
	name VARCHAR(100) NOT NULL, 
	PRIMARY KEY (id), 
	UNIQUE (name)
)

;

CREATE TABLE news_sources (
	id INTEGER NOT NULL, 
	url TEXT NOT NULL, 
	PRIMARY KEY (id)
)

;

CREATE TABLE system_logs (
	id INTEGER NOT NULL, 
	event TEXT NOT NULL, 
	created TEXT NOT NULL, 
	PRIMARY KEY (id)
)

;

CREATE TABLE users (
	id INTEGER NOT NULL, 
	email VARCHAR(200) NOT NULL, 
	password TEXT NOT NULL, 
	PRIMARY KEY (id), 
	UNIQUE (email)
)

;

CREATE TABLE model_metrics (
	id INTEGER NOT NULL, 
	model_id INTEGER NOT NULL, 
	metrics TEXT NOT NULL, 
	PRIMARY KEY (id), 
	FOREIGN KEY(model_id) REFERENCES models (id)
)

;
CREATE INDEX ix_model_metrics_model_id ON model_metrics (model_id);

CREATE TABLE news (
	id INTEGER NOT NULL, 
	source_id INTEGER NOT NULL, 
	category_id INTEGER NOT NULL, 
	body TEXT NOT NULL, 
	PRIMARY KEY (id), 
	FOREIGN KEY(source_id) REFERENCES news_sources (id), 
	FOREIGN KEY(category_id) REFERENCES categories (id)
)

;
CREATE INDEX ix_news_source_id ON news (source_id);
CREATE INDEX ix_news_category_id ON news (category_id);

CREATE TABLE predictions (
	id INTEGER NOT NULL, 
	news_id INTEGER NOT NULL, 
	model_id INTEGER NOT NULL, 
	risk FLOAT NOT NULL, 
	result TEXT NOT NULL, 
	PRIMARY KEY (id), 
	CHECK (risk BETWEEN 0 AND 1), 
	FOREIGN KEY(news_id) REFERENCES news (id), 
	FOREIGN KEY(model_id) REFERENCES models (id)
)

;
CREATE INDEX ix_predictions_news_id ON predictions (news_id);
CREATE INDEX ix_predictions_model_id ON predictions (model_id);

CREATE TABLE analysis_history (
	id INTEGER NOT NULL, 
	user_id INTEGER NOT NULL, 
	prediction_id INTEGER NOT NULL, 
	created TEXT NOT NULL, 
	favorite BOOLEAN NOT NULL, 
	PRIMARY KEY (id), 
	FOREIGN KEY(user_id) REFERENCES users (id), 
	FOREIGN KEY(prediction_id) REFERENCES predictions (id)
)

;
CREATE INDEX ix_analysis_history_prediction_id ON analysis_history (prediction_id);
CREATE INDEX ix_analysis_history_user_id ON analysis_history (user_id);

CREATE TABLE chat_history (
	id INTEGER NOT NULL, 
	analysis_id INTEGER NOT NULL, 
	question TEXT NOT NULL, 
	answer TEXT NOT NULL, 
	PRIMARY KEY (id), 
	FOREIGN KEY(analysis_id) REFERENCES analysis_history (id)
)

;
CREATE INDEX ix_chat_history_analysis_id ON chat_history (analysis_id);

CREATE TABLE evidence (
	id INTEGER NOT NULL, 
	analysis_id INTEGER NOT NULL, 
	url TEXT NOT NULL, 
	statement TEXT NOT NULL, 
	PRIMARY KEY (id), 
	FOREIGN KEY(analysis_id) REFERENCES analysis_history (id)
)

;
CREATE INDEX ix_evidence_analysis_id ON evidence (analysis_id);

CREATE TABLE feedback (
	id INTEGER NOT NULL, 
	analysis_id INTEGER NOT NULL, 
	rating INTEGER NOT NULL, 
	PRIMARY KEY (id), 
	CHECK (rating IN (-1,1)), 
	FOREIGN KEY(analysis_id) REFERENCES analysis_history (id)
)

;
CREATE INDEX ix_feedback_analysis_id ON feedback (analysis_id);

CREATE TABLE reports (
	id INTEGER NOT NULL, 
	analysis_id INTEGER NOT NULL, 
	created TEXT NOT NULL, 
	PRIMARY KEY (id), 
	FOREIGN KEY(analysis_id) REFERENCES analysis_history (id)
)

;
CREATE INDEX ix_reports_analysis_id ON reports (analysis_id);
CREATE VIEW analysis_fact AS SELECT h.id,h.user_id,h.created,h.favorite,p.risk,n.body,c.name AS category,s.url,m.name AS model
FROM analysis_history h JOIN predictions p ON h.prediction_id=p.id JOIN news n ON p.news_id=n.id
JOIN categories c ON c.id=n.category_id JOIN news_sources s ON s.id=n.source_id JOIN models m ON m.id=p.model_id;
CREATE TRIGGER log_feedback AFTER INSERT ON feedback BEGIN INSERT INTO system_logs(event,created) VALUES('vote',datetime('now')); END;