-- Q01
SELECT count(*) FROM analysis_fact;
-- Q02
SELECT avg(risk) FROM analysis_fact;
-- Q03
SELECT count(*) FROM analysis_fact WHERE risk>=0.5;
-- Q04
SELECT avg(CASE WHEN risk>=0.5 THEN 1.0 ELSE 0 END) FROM analysis_fact;
-- Q05
SELECT id,risk FROM analysis_fact ORDER BY abs(risk-0.5) LIMIT 10;
-- Q06
SELECT id,length(body) FROM analysis_fact ORDER BY length(body) DESC LIMIT 10;
-- Q07
SELECT count(*) FROM analysis_fact WHERE favorite;
-- Q08
SELECT count(DISTINCT user_id) FROM analysis_fact;
-- Q09
SELECT rating,count(*) FROM feedback GROUP BY rating;
-- Q10
SELECT analysis_id,count(*) FROM chat_history GROUP BY analysis_id;
-- Q11
SELECT url,count(*) FROM evidence GROUP BY url;
-- Q12
SELECT analysis_id,count(*) FROM reports GROUP BY analysis_id;
-- Q13
SELECT event,count(*) FROM system_logs GROUP BY event;
-- Q14
SELECT model_id,count(*) FROM model_metrics GROUP BY model_id;
-- Q15
SELECT user_id,max(created) FROM analysis_fact GROUP BY user_id;
-- Q16
SELECT user_id, count(*) AS value FROM analysis_fact GROUP BY user_id ORDER BY value DESC;
-- Q17
SELECT user_id, avg(risk) AS value FROM analysis_fact GROUP BY user_id ORDER BY value DESC;
-- Q18
SELECT user_id, avg(length(body)) AS value FROM analysis_fact GROUP BY user_id ORDER BY value DESC;
-- Q19
SELECT category, count(*) AS value FROM analysis_fact GROUP BY category ORDER BY value DESC;
-- Q20
SELECT category, avg(risk) AS value FROM analysis_fact GROUP BY category ORDER BY value DESC;
-- Q21
SELECT category, avg(length(body)) AS value FROM analysis_fact GROUP BY category ORDER BY value DESC;
-- Q22
SELECT model, count(*) AS value FROM analysis_fact GROUP BY model ORDER BY value DESC;
-- Q23
SELECT model, avg(risk) AS value FROM analysis_fact GROUP BY model ORDER BY value DESC;
-- Q24
SELECT model, avg(length(body)) AS value FROM analysis_fact GROUP BY model ORDER BY value DESC;
-- Q25
SELECT url, count(*) AS value FROM analysis_fact GROUP BY url ORDER BY value DESC;
-- Q26
SELECT url, avg(risk) AS value FROM analysis_fact GROUP BY url ORDER BY value DESC;
-- Q27
SELECT url, avg(length(body)) AS value FROM analysis_fact GROUP BY url ORDER BY value DESC;
-- Q28
SELECT substr(created,1,10), count(*) AS value FROM analysis_fact GROUP BY substr(created,1,10) ORDER BY value DESC;
-- Q29
SELECT substr(created,1,10), avg(risk) AS value FROM analysis_fact GROUP BY substr(created,1,10) ORDER BY value DESC;
-- Q30
SELECT substr(created,1,10), avg(length(body)) AS value FROM analysis_fact GROUP BY substr(created,1,10) ORDER BY value DESC;