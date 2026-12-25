# SQLite results | INR and percentages

All queries run in build.py. The live view selects week > 0.

Question | Result | SQL
---|---|---
1 Delivered | 316981 | `SELECT COUNT(*) FROM orders`
2 Net GMV (INR) | Bengaluru 32,123,771.740000 / Mumbai 29,164,027.490000 / Gurugram 17,017,372.660000 / Hyderabad 16,815,852.520000 | `SELECT city, ROUND(SUM(gmv-refund),2) AS net_gmv FROM live GROUP BY city ORDER BY net_gmv DESC`
3 Night share % | 16.890391 | `SELECT 100*AVG(band='Night') FROM live`
4 AOV | Day 575.300771 / Night 475.075972 | `SELECT band,AVG(gmv) FROM live GROUP BY band`
5 On time % | Day 66.584016 / Night 80.312170 | `SELECT band,100*AVG(ontime) FROM live GROUP BY band`
6 CM/order | Day 97.174278 / Night -21.521775 | `SELECT band,AVG(cm) FROM live GROUP BY band`
7 Lowest night CM | Hyderabad -52.143089 | `SELECT city,AVG(cm) AS margin FROM live WHERE band='Night' GROUP BY city ORDER BY margin LIMIT 1`
8 Repeat % | 85.715879 | `SELECT 100*AVG(k>=2) FROM (SELECT customer_id,COUNT(*) k FROM live WHERE band='Night' GROUP BY customer_id)`
9 Refund % | Day 1.810398 / Night 2.718752 | `SELECT band,100*SUM(refund)/SUM(gmv) FROM live GROUP BY band`
10 Extra rows | 3702 | `SELECT COUNT(*)-COUNT(DISTINCT id) FROM raw`
11 UTC rows | 102224 | `SELECT SUM(utc) FROM raw`
12 Free / control / lift % | 0.746706 0.650129 14.854998 | `WITH rates AS (SELECT experiment_group g,1.0*COUNT(order_id)/COUNT(DISTINCT u.customer_id) r FROM users u LEFT JOIN live l ON l.customer_id=u.customer_id AND band='Night' GROUP BY g) SELECT f.r,c.r,100*(f.r/c.r-1) FROM rates f,rates c WHERE f.g='free_delivery' AND c.g='control'`
