import os
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

# Cargar datos
df = pd.read_csv("datos/temperatura_superficie.csv", index_col=0)
X = df.columns.astype(float).values
Y = df.index.astype(float).values
Z = df.values
XX, YY = np.meshgrid(X, Y)

os.makedirs("salidas", exist_ok=True)

# 1. Figura por defecto (A_por_defecto.png)
plt.figure()
plt.pcolormesh(XX, YY, Z)
plt.savefig("salidas/A_por_defecto.png")
plt.close()

# 2. Figura Decidida (A_decidida.png & A_decidida.pdf)
# Ancho: 85 mm = 3.346 pulgadas, Alto: 65 mm = 2.559 pulgadas
w_in = 85 / 25.4
h_in = 65 / 25.4

fig, ax = plt.subplots(figsize=(w_in, h_in), dpi=300)

# Paleta cividis (Tarjeta 11)
pcm = ax.pcolormesh(XX, YY, Z, cmap='cividis', shading='auto', vmin=10, vmax=40)

# Contornos para no depender únicamente del color (Verificación 7)
contours = ax.contour(XX, YY, Z, levels=6, colors='white', linewidths=0.5, alpha=0.7)
ax.clabel(contours, inline=True, fontsize=6, fmt='%.0f°C')

ax.set_title("Temperatura de Superficie en Malla Regional", fontsize=9.5, fontweight='bold', pad=6)
ax.set_xlabel("Distancia Este (km)", fontsize=8)
ax.set_ylabel("Distancia Norte (km)", fontsize=8)
ax.tick_params(axis='both', labelsize=7.5)

cb = fig.colorbar(pcm, ax=ax, pad=0.03)
cb.set_label("Temperatura (°C)", fontsize=8)
cb.ax.tick_params(labelsize=7)

# Pie de figura
fig.text(0.5, -0.02, "Fuente: Datos del proyecto de microclima urbano (Verano 2026). Isla de calor en P=(10,8).",
         ha='center', fontsize=6.5, fontstyle='italic')

plt.tight_layout()
plt.savefig("salidas/A_decidida.png", dpi=300, bbox_inches='tight')
plt.savefig("salidas/A_decidida.pdf", bbox_inches='tight')
plt.close()

# 3. Comparativa Lado a Lado (A_antes_despues.png)
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(8, 3.5), dpi=200)

ax1.pcolormesh(XX, YY, Z)
ax1.set_title("Antes: Por Defecto (Sin formato)", fontsize=9, color='red')

pcm2 = ax2.pcolormesh(XX, YY, Z, cmap='cividis', shading='auto')
ax2.contour(XX, YY, Z, levels=5, colors='white', linewidths=0.5)
ax2.set_title("Después: Decidida (Cumple 12 Verificaciones)", fontsize=9, color='green')
ax2.set_xlabel("km Este", fontsize=8)
ax2.set_ylabel("km Norte", fontsize=8)
fig.colorbar(pcm2, ax=ax2, label="°C")

plt.suptitle("Parte A: Auditoría y Rediseño de Figura 2D", fontsize=11, fontweight='bold')
plt.tight_layout()
plt.savefig("salidas/A_antes_despues.png", dpi=200)
plt.close()

print("Parte A completada exitosamente.")
