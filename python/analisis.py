"""
Análisis exploratorio de ventas — Tienda online
Proyecto de portafolio (Data Analyst)

Responde preguntas de negocio clave a partir del dataset de ventas
y genera visualizaciones para el reporte.
"""
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker

plt.rcParams["font.family"] = "DejaVu Sans"
plt.rcParams["axes.spines.top"] = False
plt.rcParams["axes.spines.right"] = False

COLOR_PRIMARY = "#0e5a63"
COLOR_ACCENT = "#38bdf8"
COLOR_SOFT = "#5eead4"

df = pd.read_csv("../data/ventas_tienda_online.csv", parse_dates=["order_date"])
df["mes"] = df["order_date"].dt.to_period("M").astype(str)

# 1. Tendencia de ingreso mensual
ingreso_mensual = df.groupby("mes")["ingreso"].sum().reset_index()

fig, ax = plt.subplots(figsize=(10, 4.5))
ax.plot(ingreso_mensual["mes"], ingreso_mensual["ingreso"] / 1e6,
        marker="o", color=COLOR_PRIMARY, linewidth=2)
ax.set_title("Ingreso mensual (2024–2025)")
ax.set_ylabel("Ingreso (millones COP)")
ax.set_xticks(range(0, len(ingreso_mensual), 2))
ax.set_xticklabels(ingreso_mensual["mes"][::2], rotation=45, ha="right")
ax.yaxis.set_major_formatter(mticker.FormatStrFormatter("$%.0f"))
fig.tight_layout()
fig.savefig("../charts/01_ingreso_mensual.png", dpi=150)
plt.close(fig)

# 2. Top 10 productos por ingreso
top_productos = (df.groupby("producto")["ingreso"].sum()
                  .sort_values(ascending=False).head(10) / 1e6)

fig, ax = plt.subplots(figsize=(9, 5))
top_productos.sort_values().plot(kind="barh", ax=ax, color=COLOR_ACCENT)
ax.set_title("Top 10 productos por ingreso")
ax.set_xlabel("Ingreso (millones COP)")
ax.set_ylabel("")
fig.tight_layout()
fig.savefig("../charts/02_top_productos.png", dpi=150)
plt.close(fig)

# 3. Ingreso por categoría
ingreso_categoria = df.groupby("categoria")["ingreso"].sum().sort_values(ascending=False)

fig, ax = plt.subplots(figsize=(7, 5))
colors = [COLOR_PRIMARY, COLOR_ACCENT, COLOR_SOFT, "#94a3b8", "#c7d2fe"]
ax.pie(ingreso_categoria, labels=ingreso_categoria.index, autopct="%1.0f%%",
       colors=colors, startangle=90, wedgeprops={"edgecolor": "white"})
ax.set_title("Participación de ingreso por categoría")
fig.tight_layout()
fig.savefig("../charts/03_categoria.png", dpi=150)
plt.close(fig)

# 4. Ingreso por región
ingreso_region = df.groupby("region")["ingreso"].sum().sort_values(ascending=False) / 1e6

fig, ax = plt.subplots(figsize=(8, 4.5))
ingreso_region.plot(kind="bar", ax=ax, color=COLOR_PRIMARY)
ax.set_title("Ingreso por región")
ax.set_ylabel("Ingreso (millones COP)")
ax.set_xlabel("")
plt.xticks(rotation=0)
fig.tight_layout()
fig.savefig("../charts/04_region.png", dpi=150)
plt.close(fig)

# 5. Clientes nuevos vs. recurrentes
segmento = df.groupby("segmento_cliente").agg(
    ingreso_total=("ingreso", "sum"),
    pedidos=("order_id", "nunique"),
)
segmento["ticket_promedio"] = segmento["ingreso_total"] / segmento["pedidos"]

fig, axes = plt.subplots(1, 2, figsize=(10, 4.5))
axes[0].bar(segmento.index, segmento["ingreso_total"] / 1e6, color=[COLOR_PRIMARY, COLOR_ACCENT])
axes[0].set_title("Ingreso total por segmento")
axes[0].set_ylabel("Millones COP")

axes[1].bar(segmento.index, segmento["ticket_promedio"] / 1000, color=[COLOR_PRIMARY, COLOR_ACCENT])
axes[1].set_title("Ticket promedio por segmento")
axes[1].set_ylabel("Miles COP")
fig.tight_layout()
fig.savefig("../charts/05_segmento_cliente.png", dpi=150)
plt.close(fig)

print("Gráficos generados en /charts")
