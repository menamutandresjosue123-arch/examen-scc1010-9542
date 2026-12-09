import os
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.colors import LightSource

df = pd.read_csv("datos/temperatura_superficie.csv", index_col=0)
X = df.columns.astype(float).values
Y = df.index.astype(float).values
Z = df.values
XX, YY = np.meshgrid(X, Y)

os.makedirs("salidas", exist_ok=True)

# B1 & B2: Superficie 3D (Elevación 15°, Azimut 30°)
fig = plt.figure(figsize=(6, 4.5), dpi=200)
ax = fig.add_subplot(111, projection='3d')
surf = ax.plot_surface(XX, YY, Z, cmap='cividis', edgecolor='none', alpha=0.9)
ax.view_init(elev=15, azim=30)
ax.set_title("Superficie 3D de Temperatura (Elev: 15°, Azim: 30°)", fontsize=10, fontweight='bold')
ax.set_xlabel("X (km)", fontsize=8)
ax.set_ylabel("Y (km)", fontsize=8)
ax.set_zlabel("Temperatura (°C)", fontsize=8)
fig.colorbar(surf, ax=ax, shrink=0.5, aspect=10, label="°C")
plt.tight_layout()
plt.savefig("salidas/B_superficie.png", dpi=200)
plt.close()

# Vista opuesta (Azimut 30 + 180 = 210°)
fig = plt.figure(figsize=(6, 4.5), dpi=200)
ax = fig.add_subplot(111, projection='3d')
surf = ax.plot_surface(XX, YY, Z, cmap='cividis', edgecolor='none', alpha=0.9)
ax.view_init(elev=15, azim=210)
ax.set_title("Superficie 3D - Vista Opuesta (Azim: 210°)", fontsize=10, fontweight='bold')
ax.set_xlabel("X (km)", fontsize=8)
ax.set_ylabel("Y (km)", fontsize=8)
ax.set_zlabel("Temperatura (°C)", fontsize=8)
fig.colorbar(surf, ax=ax, shrink=0.5, aspect=10, label="°C")
plt.tight_layout()
plt.savefig("salidas/B_vista_opuesta.png", dpi=200)
plt.close()

# B3: Transformación Geométrica en 2D (Tarjeta 11: Escala 1.5 en X, Rotación 60° en P=(10,8))
Px, Py = 10.0, 8.0

# Matrices
S = np.array([[1.5, 0, 0], [0, 1, 0], [0, 0, 1]])
T1 = np.array([[1, 0, -Px], [0, 1, -Py], [0, 0, 1]])
rad = np.radians(60.0)
R = np.array([[np.cos(rad), -np.sin(rad), 0], [np.sin(rad), np.cos(rad), 0], [0, 0, 1]])
T2 = np.array([[1, 0, Px], [0, 1, Py], [0, 0, 1]])

T_total = T2 @ R @ T1 @ S

print("Matriz T_total calculada en Python:")
print(np.round(T_total, 4))

# Transformar rejilla de contorno
grid_pts = np.column_stack([XX.ravel(), YY.ravel(), np.ones(XX.size)]).T
trans_pts = T_total @ grid_pts

X_trans = trans_pts[0, :].reshape(XX.shape)
Y_trans = trans_pts[1, :].reshape(YY.shape)

plt.figure(figsize=(6, 5), dpi=200)
plt.plot(XX[0, :], YY[0, :], 'k--', alpha=0.5, label='Rejilla Original')
plt.plot(XX[-1, :], YY[-1, :], 'k--', alpha=0.5)
plt.plot(XX[:, 0], YY[:, 0], 'k--', alpha=0.5)
plt.plot(XX[:, -1], YY[:, -1], 'k--', alpha=0.5)

plt.plot(X_trans[0, :], Y_trans[0, :], 'r-', label='Rejilla Transformada (T)')
plt.plot(X_trans[-1, :], Y_trans[-1, :], 'r-')
plt.plot(X_trans[:, 0], Y_trans[:, 0], 'r-')
plt.plot(X_trans[:, -1], Y_trans[:, -1], 'r-')

plt.scatter([Px], [Py], color='blue', s=80, zorder=5, label='Pivote P=(10,8)')
plt.title("B3: Transformación Geométrica de Rejilla (Escala 1.5x, Rotación 60°)", fontsize=9.5, fontweight='bold')
plt.xlabel("X (km)", fontsize=8)
plt.ylabel("Y (km)", fontsize=8)
plt.legend(fontsize=8)
plt.grid(True, linestyle=':', alpha=0.6)
plt.axis('equal')
plt.tight_layout()
plt.savefig("salidas/B_transformacion.png", dpi=200)
plt.close()

# B4: Iluminación / Sombras (Luz Azimut 315°, Altitud 45°)
ls1 = LightSource(azdeg=315, altdeg=45)
rgb1 = ls1.shade(Z, cmap=plt.cm.cividis, vert_exag=0.1, blend_mode='overlay')

fig, ax = plt.subplots(figsize=(5.5, 4.5), dpi=200)
ax.imshow(rgb1, extent=[X.min(), X.max(), Y.min(), Y.max()], origin='lower')
ax.set_title("B4: Sombreado con Luz de Tarjeta (Azim: 315°, Alt: 45°)", fontsize=9.5, fontweight='bold')
ax.set_xlabel("X (km)", fontsize=8)
ax.set_ylabel("Y (km)", fontsize=8)
plt.tight_layout()
plt.savefig("salidas/B_luz_tarjeta.png", dpi=200)
plt.close()

# Luz opuesta (Azimut 315 - 180 = 135°)
ls2 = LightSource(azdeg=135, altdeg=45)
rgb2 = ls2.shade(Z, cmap=plt.cm.cividis, vert_exag=0.1, blend_mode='overlay')

fig, ax = plt.subplots(figsize=(5.5, 4.5), dpi=200)
ax.imshow(rgb2, extent=[X.min(), X.max(), Y.min(), Y.max()], origin='lower')
ax.set_title("B4: Sombreado con Luz Opuesta (Azim: 135°, Alt: 45°)", fontsize=9.5, fontweight='bold')
ax.set_xlabel("X (km)", fontsize=8)
ax.set_ylabel("Y (km)", fontsize=8)
plt.tight_layout()
plt.savefig("salidas/B_luz_opuesta.png", dpi=200)
plt.close()

print("Parte B completada exitosamente.")
