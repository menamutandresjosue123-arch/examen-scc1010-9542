import os
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

df = pd.read_csv("datos/temperatura_superficie.csv", index_col=0)
Z = df.values.ravel()

n_classes = 5
quant_bounds = np.quantile(Z, np.linspace(0, 1, n_classes + 1))

# Conteo automático de puntos y bytes
counts = []
bytes_list = []
labels = []

for i in range(n_classes):
    low, high = quant_bounds[i], quant_bounds[i+1]
    if i == n_classes - 1:
        mask = (Z >= low) & (Z <= high)
    else:
        mask = (Z >= low) & (Z < high)
    cnt = int(np.sum(mask))
    counts.append(cnt)
    bytes_list.append(cnt * 8)
    labels.append(f"Clase {i+1} ({low:.1f}-{high:.1f}°C)")

total_points = sum(counts)
total_bytes = sum(bytes_list)

print(f"VERIFICACIÓN DE FLUJO DE DATOS:")
print(f"Puntos totales contabilizados: {total_points} (Esperado: 441)")
print(f"Bytes totales contabilizados: {total_bytes} bytes (441 * 8 bytes)")
assert total_points == 441, "Error: Las sumas no cuadran."

os.makedirs("salidas", exist_ok=True)

# Generar HTML Sankey interactivo autosostenido
html_content = f"""<!DOCTYPE html>
<html>
<head>
  <script src="https://cdn.plot.ly/plotly-2.27.0.min.js"></script>
</head>
<body>
  <div id="sankey" style="width:700px; height:450px;"></div>
  <script>
    var data = [{{
      type: "sankey",
      orientation: "h",
      node: {{
        pad: 15,
        thickness: 20,
        line: {{ color: "black", width: 0.5 }},
        label: ["Matriz Total ({total_points} pts)", "{labels[0]}", "{labels[1]}", "{labels[2]}", "{labels[3]}", "{labels[4]}"],
        color: ["#1f77b4", "#440154", "#3b528b", "#21908d", "#5dc863", "#fde725"]
      }},
      link: {{
        source: [0, 0, 0, 0, 0],
        target: [1, 2, 3, 4, 5],
        value: {counts}
      }}
    }}];
    Plotly.newPlot('sankey', data, {{title: "Síntesis de Flujo de Datos por Clases (Tarjeta 11)"}});
  </script>
</body>
</html>"""

with open("salidas/C_sintesis.html", "w", encoding="utf-8") as f:
    f.write(html_content)

# Generar versión estática PNG (Treemap / Bar Chart de Síntesis)
fig, ax = plt.subplots(figsize=(6, 4), dpi=200)
colors = plt.cm.cividis(np.linspace(0.1, 0.9, n_classes))
bars = ax.bar(labels, counts, color=colors, edgecolor='black')
ax.set_title("Síntesis Medida: Conteo de Puntos por Clase", fontsize=10, fontweight='bold')
ax.set_ylabel("Número de Puntos", fontsize=8)
ax.tick_params(axis='x', rotation=25, labelsize=7.5)

for bar in bars:
    yval = bar.get_height()
    ax.text(bar.get_x() + bar.get_width()/2.0, yval + 1, f"{yval} pts\n({yval*8} B)", ha='center', va='bottom', fontsize=7.5)

plt.tight_layout()
plt.savefig("salidas/C_sintesis.png", dpi=200)
plt.close()

print("Parte C3 (medir_flujo) completada exitosamente.")
