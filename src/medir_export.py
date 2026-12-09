import os
from PIL import Image

gif_path = "salidas/D_final.gif"
mp4_path = "salidas/D_final.mp4"

gif_bytes = os.path.getsize(gif_path)
mp4_bytes = os.path.getsize(mp4_path) if os.path.exists(mp4_path) else 0

img = Image.open(gif_path)
n_frames = 0
colors_count = []

try:
    while True:
        n_frames += 1
        palette = img.getpalette()
        if palette:
            colors_count.append(len(set(palette)) // 3)
        else:
            colors_count.append(256)
        img.seek(img.tell() + 1)
except EOFError:
    pass

expected_duration = n_frames * 0.1

print("==========================================")
print("MEDICIÓN DE EXPORTACIÓN ANIMADA (D4)")
print("==========================================")
print(f"Archivo GIF: {gif_path}")
print(f"  - Tamaño: {gif_bytes} bytes ({gif_bytes/1024:.2f} KB)")
print(f"  - Número de cuadros: {n_frames}")
print(f"  - Duración esperada: {expected_duration:.2f} segundos")
print(f"  - Colores promedio por cuadro: {sum(colors_count)/len(colors_count):.1f}")
if mp4_bytes > 0:
    print(f"Archivo MP4: {mp4_path}")
    print(f"  - Tamaño: {mp4_bytes} bytes ({mp4_bytes/1024:.2f} KB)")
    print(f"  - Compresión MP4 vs GIF: {((1 - mp4_bytes/gif_bytes)*100):.1f}% de reducción")
print("==========================================")
