SELECT warehouse, COUNT(*) AS shipments,
       SUM(CASE WHEN dispatch_hours <= sla_hours THEN 1 ELSE 0 END) AS on_time,
       ROUND(100.0 * SUM(CASE WHEN dispatch_hours <= sla_hours THEN 1 ELSE 0 END) / COUNT(*), 2) AS sla_pct,
       ROUND(AVG(dispatch_hours), 2) AS avg_dispatch_hours
FROM shipments
GROUP BY warehouse
ORDER BY sla_pct, warehouse;
