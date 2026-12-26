SELECT warehouse, priority, COUNT(*) AS breaches,
       ROUND(AVG(dispatch_hours - sla_hours), 2) AS avg_breach_hours
FROM shipments
WHERE dispatch_hours > sla_hours
GROUP BY warehouse, priority
ORDER BY breaches DESC, warehouse, priority;
