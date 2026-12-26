-- Revenue excludes returned orders. Amounts are stored as integer cents.
SELECT substr(order_date, 1, 7) AS month,
       COUNT(*) AS orders,
       ROUND(SUM(quantity * unit_price_cents * (100-discount_pct) / 100.0) / 100, 2) AS net_revenue,
       ROUND(SUM(quantity * (unit_price_cents * (100-discount_pct) / 100.0 - unit_cost_cents)) / 100, 2) AS gross_profit
FROM orders
WHERE returned = 0
GROUP BY month
ORDER BY month;
