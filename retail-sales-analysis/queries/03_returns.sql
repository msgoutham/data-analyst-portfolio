SELECT category, COUNT(*) AS orders, SUM(returned) AS returned_orders,
       ROUND(100.0 * SUM(returned) / COUNT(*), 2) AS return_rate_pct
FROM orders
GROUP BY category
ORDER BY return_rate_pct DESC, category;
