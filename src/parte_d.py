import os
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from PIL import Image

df = pd.read_csv("datos/temperatura_superficie.csv", index_col=0)
X = df.columns.astype(float).values
Y = df.index.astype(float).values
Z = df.values
XX, YY = np.meshgrid(X, Y)

os.makedirs("salidas", exist_ok=True)
os.makedirs("evidencia", exist_ok=True)
os.makedirs("scratch_frames", exist_ok=True)

# Tarjeta 11: N=20 frames, fps=10
n_frames = 20
fps = 10

# 1. D1 & D2: Tweening Escala Fija vs Escala Libre
frames_fija = []
frames_libre = []

elevs = np.linspace(15, 45, n_frames)
azims = np.linspace(30, 120, n_frames)

for i in range(n_frames):
    # Fija
    fig = plt.figure(figsize=(4, 3), dpi=100)
    ax = fig.add_subplot(111, projection='3d')
    surf = ax.plot_surface(XX, YY, Z, cmap='cividis', vmin=10, vmax=40)
    ax.view_init(elev=elevs[i], azim=azims[i])
    ax.set_title(f"Escala Fija - Frame {i+1}", fontsize=8)
    plt.tight_layout()
    path_f = f"scratch_frames/fija_{i:02d}.png"
    plt.savefig(path_f)
    plt.close()
    frames_fija.append(Image.open(path_f))

    # Libre
    fig = plt.figure(figsize=(4, 3), dpi=100)
    ax = fig.add_subplot(111, projection='3d')
    surf = ax.plot_surface(XX, YY, Z, cmap='cividis')
    ax.view_init(elev=elevs[i], azim=azims[i])
    ax.set_title(f"Escala Libre - Frame {i+1}", fontsize=8)
    plt.tight_layout()
    path_l = f"scratch_frames/libre_{i:02d}.png"
    plt.savefig(path_l)
    plt.close()
    frames_libre.append(Image.open(path_l))

# Guardar GIFs de Tweening
frames_fija[0].save("salidas/D_tween.gif", save_all=True, append_images=frames_fija[1:], duration=100, loop=0)
frames_libre[0].save("salidas/D_tween_libre.gif", save_all=True, append_images=frames_libre[1:], duration=100, loop=0)

# Imagen comparativa en cuadro intermedio (frame 10)
img_f = Image.open("scratch_frames/fija_10.png")
img_l = Image.open("scratch_frames/libre_10.png")

comp = Image.new('RGB', (img_f.width * 2, img_f.height))
comp.paste(img_f, (0, 0))
comp.paste(img_l, (img_f.width, 0))
comp.save("evidencia/D_fija_vs_libre.png")

# 2. D3: Producto Final Animado (Tarjeta 11: Easing suave aplicado a la CÁMARA)
final_frames = []

# Título
fig, ax = plt.subplots(figsize=(4, 3), dpi=100)
ax.text(0.5, 0.6, "Examen Final SCC1010\nTarjeta 11 - Animación 3D", color='white', ha='center', va='center', fontsize=10, fontweight='bold')
ax.text(0.5, 0.3, "Estudiante 9542", color='cyan', ha='center', va='center', fontsize=8)
ax.axis('off')
fig.savefig("scratch_frames/title.png", facecolor='#19232d')
plt.close()
t_frame = Image.open("scratch_frames/title.png")
for _ in range(10):
    final_frames.append(t_frame)

# Tweening
final_frames.extend(frames_fija)

# Rotación 360° con Easing cúbico suave en Azimut
t_vec = np.linspace(0, 1, 30)
easing_vec = t_vec**3
rot_azims = 120 + easing_vec * 360

for i in range(30):
    fig = plt.figure(figsize=(4, 3), dpi=100)
    ax = fig.add_subplot(111, projection='3d')
    ax.plot_surface(XX, YY, Z, cmap='cividis', vmin=10, vmax=40)
    ax.view_init(elev=45, azim=rot_azims[i])
    ax.set_title("Rotación 360° (Easing Cámara)", fontsize=8)
    plt.tight_layout()
    path_r = f"scratch_frames/rot_{i:02d}.png"
    plt.savefig(path_r)
    plt.close()
    final_frames.append(Image.open(path_r))

# Guardar GIF final
final_frames[0].save("salidas/D_final.gif", save_all=True, append_images=final_frames[1:], duration=100, loop=0)

# Generar MP4 con ffmpeg
os.system("ffmpeg -y -i salidas/D_final.gif -pix_fmt yuv420p salidas/D_final.mp4 > /dev/null 2>&1")

print("Parte D1-D3 completada exitosamente.")
