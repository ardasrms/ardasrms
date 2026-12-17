|Tablo|Alan|Tür|Kural|
|---|---|---|---|
|categories|id|INTEGER|PK|
|categories|name|VARCHAR(100)|NOT NULL|
|models|id|INTEGER|PK|
|models|name|VARCHAR(100)|NOT NULL|
|news_sources|id|INTEGER|PK|
|news_sources|url|TEXT|NOT NULL|
|system_logs|id|INTEGER|PK|
|system_logs|event|TEXT|NOT NULL|
|system_logs|created|TEXT|NOT NULL|
|users|id|INTEGER|PK|
|users|email|VARCHAR(200)|NOT NULL|
|users|password|TEXT|NOT NULL|
|model_metrics|id|INTEGER|PK|
|model_metrics|model_id|INTEGER|models.id|
|model_metrics|metrics|TEXT|NOT NULL|
|news|id|INTEGER|PK|
|news|source_id|INTEGER|news_sources.id|
|news|category_id|INTEGER|categories.id|
|news|body|TEXT|NOT NULL|
|predictions|id|INTEGER|PK|
|predictions|news_id|INTEGER|news.id|
|predictions|model_id|INTEGER|models.id|
|predictions|risk|FLOAT|NOT NULL|
|predictions|result|TEXT|NOT NULL|
|analysis_history|id|INTEGER|PK|
|analysis_history|user_id|INTEGER|users.id|
|analysis_history|prediction_id|INTEGER|predictions.id|
|analysis_history|created|TEXT|NOT NULL|
|analysis_history|favorite|BOOLEAN|NOT NULL|
|chat_history|id|INTEGER|PK|
|chat_history|analysis_id|INTEGER|analysis_history.id|
|chat_history|question|TEXT|NOT NULL|
|chat_history|answer|TEXT|NOT NULL|
|evidence|id|INTEGER|PK|
|evidence|analysis_id|INTEGER|analysis_history.id|
|evidence|url|TEXT|NOT NULL|
|evidence|statement|TEXT|NOT NULL|
|feedback|id|INTEGER|PK|
|feedback|analysis_id|INTEGER|analysis_history.id|
|feedback|rating|INTEGER|NOT NULL|
|reports|id|INTEGER|PK|
|reports|analysis_id|INTEGER|analysis_history.id|
|reports|created|TEXT|NOT NULL|