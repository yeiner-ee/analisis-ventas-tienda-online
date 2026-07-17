-- =========================================================
-- Análisis de ventas — Tienda online
-- Tabla: ventas (order_id, order_date, customer_id, segmento_cliente,
--                region, canal, metodo_pago, producto, categoria,
--                cantidad, precio_unitario, descuento_pct, ingreso)
-- =========================================================

-- 1. Ingreso total y número de pedidos por mes (tendencia de ventas)
SELECT
    strftime('%Y-%m', order_date) AS mes,
    COUNT(DISTINCT order_id)      AS pedidos,
    ROUND(SUM(ingreso), 0)        AS ingreso_total
FROM ventas
GROUP BY mes
ORDER BY mes;

-- 2. Top 10 productos por ingreso generado
SELECT
    producto,
    categoria,
    SUM(cantidad)          AS unidades_vendidas,
    ROUND(SUM(ingreso), 0) AS ingreso_total
FROM ventas
GROUP BY producto, categoria
ORDER BY ingreso_total DESC
LIMIT 10;

-- 3. Ingreso por categoría de producto
SELECT
    categoria,
    ROUND(SUM(ingreso), 0)                         AS ingreso_total,
    ROUND(100.0 * SUM(ingreso) / (SELECT SUM(ingreso) FROM ventas), 1) AS pct_del_total
FROM ventas
GROUP BY categoria
ORDER BY ingreso_total DESC;

-- 4. Ingreso por región
SELECT
    region,
    COUNT(DISTINCT order_id) AS pedidos,
    ROUND(SUM(ingreso), 0)   AS ingreso_total
FROM ventas
GROUP BY region
ORDER BY ingreso_total DESC;

-- 5. Clientes nuevos vs. recurrentes: ingreso y ticket promedio
SELECT
    segmento_cliente,
    COUNT(DISTINCT order_id)                                   AS pedidos,
    ROUND(SUM(ingreso), 0)                                      AS ingreso_total,
    ROUND(SUM(ingreso) * 1.0 / COUNT(DISTINCT order_id), 0)     AS ticket_promedio
FROM ventas
GROUP BY segmento_cliente;

-- 6. Ticket promedio y participación por canal de venta
SELECT
    canal,
    COUNT(DISTINCT order_id)                               AS pedidos,
    ROUND(SUM(ingreso), 0)                                  AS ingreso_total,
    ROUND(SUM(ingreso) * 1.0 / COUNT(DISTINCT order_id), 0) AS ticket_promedio
FROM ventas
GROUP BY canal
ORDER BY ingreso_total DESC;

-- 7. Top 10 clientes por valor total comprado
SELECT
    customer_id,
    segmento_cliente,
    region,
    COUNT(DISTINCT order_id) AS pedidos,
    ROUND(SUM(ingreso), 0)   AS ingreso_total
FROM ventas
GROUP BY customer_id, segmento_cliente, region
ORDER BY ingreso_total DESC
LIMIT 10;

-- 8. Efecto de los descuentos: ingreso con vs. sin descuento aplicado
SELECT
    CASE WHEN descuento_pct > 0 THEN 'Con descuento' ELSE 'Sin descuento' END AS tipo,
    COUNT(*)                AS lineas_de_pedido,
    ROUND(SUM(ingreso), 0)  AS ingreso_total,
    ROUND(AVG(ingreso), 0)  AS ingreso_promedio_linea
FROM ventas
GROUP BY tipo;
