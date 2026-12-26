SELECT substr(order_date, 1, 7) AS month, priority, COUNT(*) AS shipments,
       ROUND(100.0 * SUM(CASE WHEN dispatch_hours <= sla_hours THEN 1 ELSE 0 END) / COUNT(*), 2) AS sla_pct,
       ROUND(AVG(MAX(dispatch_hours - sla_hours, 0)), 2) AS avg_overdue_hours_all
FROM shipments
GROUP BY month, priority
ORDER BY month, priority;
