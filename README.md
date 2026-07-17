# Análisis de ventas — Tienda online

Proyecto de análisis de datos end-to-end sobre las ventas de una tienda online,
usando **SQL, Python y Excel/dashboard** para responder preguntas reales de negocio.

## Contexto y objetivo

Una tienda online con presencia en 6 ciudades de Colombia quiere entender su
desempeño de ventas durante 2024–2025 para tomar decisiones sobre inventario,
marketing y expansión regional. El objetivo del análisis es responder:

1. ¿Cómo ha evolucionado el ingreso mes a mes? ¿Hay estacionalidad?
2. ¿Qué productos y categorías generan más ingreso?
3. ¿Qué regiones son las más fuertes?
4. ¿Los clientes recurrentes compran más que los nuevos?
5. ¿Qué canal de venta (web vs. app) tiene mejor desempeño?

## Datos

`data/ventas_tienda_online.csv` — 8,111 líneas de pedido / 4,506 pedidos
(enero 2024 – diciembre 2025), con columnas: fecha, cliente, segmento
(nuevo/recurrente), región, canal, método de pago, producto, categoría,
cantidad, precio unitario, descuento e ingreso.

*Nota: dataset generado de forma sintética pero con patrones realistas
(estacionalidad de fin de año, mezcla de categorías, distribución regional)
para fines de portafolio.*

## Herramientas y estructura del proyecto

- **SQL** (`sql/analisis_ventas.sql`): 8 consultas — tendencia mensual, top
  productos, ingreso por categoría/región, comparación de segmentos de
  cliente, ticket promedio por canal, top clientes y efecto de descuentos.
- **Python** (`python/analisis.py`): análisis exploratorio con `pandas` y
  visualizaciones con `matplotlib`.
- **Excel** (`excel/dashboard_ventas.xlsx`): dashboard con tablas dinámicas
  basadas en fórmulas (`SUMIF`, `SUMPRODUCT`) que recalculan automáticamente
  si cambian los datos crudos, más gráficos de línea, torta y barras.

## Hallazgos principales

- **Ingreso total del periodo:** $1,082.3M COP en 4,506 pedidos (ticket
  promedio ≈ $240,200 COP).
- **Estacionalidad clara:** noviembre y diciembre son consistentemente los
  meses más fuertes en ambos años (pico en diciembre 2025 con $78.7M COP),
  coherente con Black Friday y temporada navideña.
- **Concentración de ingreso:** Electrónica es la categoría líder (27.6% del
  ingreso), seguida de Deportes (20.5%) y Hogar (19.1%).
- **Producto estrella:** el Smartwatch Fit es el producto individual con
  mayor ingreso generado, por encima de los Tenis running y la Chaqueta
  impermeable.
- **Concentración geográfica:** Bogotá y Medellín concentran cerca del 56%
  del ingreso total, lo que sugiere dónde priorizar logística o campañas.
- **Clientes nuevos vs. recurrentes:** los clientes nuevos generan más
  ingreso total (mayor volumen), pero el ticket promedio es similar entre
  ambos segmentos — indica que la retención no está traduciéndose todavía
  en mayor gasto por pedido, una oportunidad para estrategias de fidelización.
- **Canal:** la app móvil tiene un ticket promedio ligeramente mayor que la
  web, aunque la web concentra más pedidos en total.

## Cómo reproducirlo

```bash
cd data && python3 generar_datos.py        # genera el dataset
cd ../python && python3 analisis.py        # genera los gráficos
cd ../excel && python3 construir_dashboard.py   # genera el dashboard Excel
```

Las consultas SQL en `sql/analisis_ventas.sql` pueden ejecutarse contra
`sql/ventas.db` (SQLite) con cualquier cliente SQL o con `sqlite3` en terminal.

---
*Proyecto de portafolio — análisis de datos aplicado a un caso de e-commerce.*
