SELECT region, category, COUNT(*) AS orders,
       ROUND(SUM(quantity * unit_price_cents * (100-discount_pct) / 100.0) / 100, 2) AS net_revenue,
       ROUND(100.0 * SUM(quantity * (unit_price_cents * (100-discount_pct) / 100.0 - unit_cost_cents))
         / NULLIF(SUM(quantity * unit_price_cents * (100-discount_pct) / 100.0), 0), 2) AS margin_pct
FROM orders
WHERE returned = 0
GROUP BY region, category
ORDER BY net_revenue DESC, region, category;
