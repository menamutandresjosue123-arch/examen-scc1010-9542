import os
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

df = pd.read_csv("datos/temperatura_superficie.csv", index_col=0)
X = df.columns.astype(float).values
Y = df.index.astype(float).values
Z = df.values
XX, YY = np.meshgrid(X, Y)

os.makedirs("salidas", exist_ok=True)

# 5 Clases para Tarjeta 11
n_classes = 5

# Cortes por Intervalos Iguales
eq_bounds = np.linspace(Z.min(), Z.max(), n_classes + 1)

# Cortes por Cuantiles
quant_bounds = np.quantile(Z.ravel(), np.linspace(0, 1, n_classes + 1))

fig, ((ax1, ax2), (ax3, ax4)) = plt.subplots(2, 2, figsize=(9, 7), dpi=200, gridspec_kw={'height_ratios': [2, 1]})

# Mapa 1: Intervalos Iguales
pcm1 = ax1.pcolormesh(XX, YY, Z, cmap='cividis', shading='auto')
ax1.contour(XX, YY, Z, levels=eq_bounds, colors='white', linewidths=1)
ax1.set_title("Intervalos Iguales (5 Clases)", fontsize=9.5, fontweight='bold')
ax1.set_ylabel("Y (km)", fontsize=8)

# Histograma 1
ax3.hist(Z.ravel(), bins=20, color='gray', alpha=0.6, edgecolor='black')
for b in eq_bounds:
    ax3.axvline(b, color='red', linestyle='--', linewidth=1)
ax3.set_title("Distribución e Intervalos Iguales", fontsize=8.5)
ax3.set_xlabel("Temperatura (°C)", fontsize=8)

# Mapa 2: Cuantiles
pcm2 = ax2.pcolormesh(XX, YY, Z, cmap='cividis', shading='auto')
ax2.contour(XX, YY, Z, levels=quant_bounds, colors='white', linewidths=1)
ax2.set_title("Cuantiles / Frecuencia Igual (5 Clases)", fontsize=9.5, fontweight='bold')

# Histograma 2
ax4.hist(Z.ravel(), bins=20, color='gray', alpha=0.6, edgecolor='black')
for b in quant_bounds:
    ax4.axvline(b, color='blue', linestyle='--', linewidth=1)
ax4.set_title("Distribución y Cuantiles", fontsize=8.5)
ax4.set_xlabel("Temperatura (°C)", fontsize=8)

plt.suptitle("Parte C: Comparativa de Cortes Espaciales (5 Clases - Tarjeta 11)", fontsize=11, fontweight='bold')
plt.tight_layout()
plt.savefig("salidas/C_cortes.png", dpi=200)
plt.close()

print("Parte C1 completada exitosamente.")
