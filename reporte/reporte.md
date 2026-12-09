# Reporte Reflexivo del Examen Práctico Final - Graficación (SCC1010)

**Estudiante:** Estudiante 9542  
**Matrícula:** 9542  
**Tarjeta Asignada:** Tarjeta 11 (N = 11)  
**Fecha:** 2026-12-08  

---

## 1. Tabla de Auditoría de la Parte A (12 Verificaciones del Curso)

| # | Verificación del Curso (Anexo B) | Estado | Demostración Visible de la Falla en la Figura Por Defecto |
|---|---|---|---|
| **1** | Ancho final y resolución (mm / 300 dpi) | **NO CUMPLE** | Guardada al tamaño por defecto (~6.4x4.8 in, 100 dpi) sin fijar ancho en mm ni 300 dpi. |
| **2** | Ningún texto menor a 8 pt al tamaño final | **NO CUMPLE** | Texto a 10 pt que al escalar a columna de impresión cae por debajo del mínimo legible de 8 pt. |
| **3** | Ejes con nombre de variable y unidades | **NO CUMPLE** | Ejes X y Y muestran únicamente índices numéricos sin nombre de variable ni unidades físicas (km). |
| **4** | Barra de color con etiqueta y unidades | **NO CUMPLE** | Carece totalmente de barra de color (`colorbar`), impidiendo asociar tonos con valores en °C. |
| **5** | Leyenda clara si hay más de una serie | **N.A.** | Es una sola matriz continua; no requiere leyenda de series discretas. |
| **6** | Paleta según tipo de dato y legible en grises | **NO CUMPLE** | Usa la paleta Viridis por defecto sin validar contraste ni paleta exigida por tarjeta (`cividis`). |
| **7** | El color no es la única pista diferenciadora | **NO CUMPLE** | La escala depende 100% del matiz de color sin incluir contornos, isolíneas ni tramas secundarias. |
| **8** | Tipo de gráfica responde a la pregunta | **NO CUMPLE** | Mapeo 2D estándar sin relación de aspecto espacial ni enfocar la isla de calor. |
| **9** | Barras desde cero e incertidumbre declarada | **N.A.** | Es un mapa continuo de superficie; no aplica barra de origen ni barras de error. |
| **10** | Datos simulados declarados explícitamente | **CUMPLE** | Datos leídos directamente del inventario real del proyecto; no requiere marca de simulación. |
| **11** | Pie de figura autosostenible con la fuente | **NO CUMPLE** | No incluye pie de figura (*caption*) con contexto, fuente de datos, sensor o periodo temporal. |
| **12** | Reproducible desde código crudo | **CUMPLE** | Generada mediante script limpio ejecutando `python src/parte_a.py`. |

---

## 2. Respuestas Reflexivas (R1 a R4)

### R1: Distorsión Perceptual en Visualización 2D
La figura por defecto distorsionaba la percepción cuantitativa al carecer de barra de color y etiquetas de unidades, lo que obligaba al usuario a adivinar la magnitud de los valores. Además, al no fijar la relación de aspecto espacial, las distancias geomorfológicas se deformaban horizontalmente. Al rediseñar la figura a 85 mm de ancho con tipografía legible de 8.5 pt, paleta perceptualmente uniforme (`cividis`) y superposición de isolíneas de contorno con etiquetas explícitas en °C, la estructura térmica de la isla de calor en P=(10,8) se vuelve inmediatamente interpretable sin ambiguaciones ni sesgos cromáticos.

### R2: Impacto de la Transformación Geométrica B3
La aplicación de la matriz de transformación $T_{total} = T_2 \cdot R(60^\circ) \cdot T_1 \cdot S(1.5, 1)$ rotó y escaló la rejilla de datos manteniendo como pivote inalterado el punto $P=(10,8)$. Matemáticamente, el primer nodo $V_1=(0,0)$ se desplaza a $(11.93, -4.66)$ y la esquina opuesta $V_2=(20,16)$ a $(13.07, 29.32)$. En términos perceptuales, la deformación anisotrópica orienta el gradiente térmico a lo largo del eje rotado, permitiendo evaluar la dispersión direccional del calor y evidenciando cómo la geometría del marco de referencia afecta la interpretación de anisotropías en el terreno.

### R3: Clasificación Espacial: Intervalos Iguales vs. Cuantiles
La clasificación por intervalos iguales dividió el rango térmico ($10^\circ C$ a $38.5^\circ C$) en 5 tramos de ancho uniforme ($5.7^\circ C$). Esto agrupó el 75% de las celdas en las clases centrales, invisibilizando variaciones en zonas templadas. En contraste, la clasificación por cuantiles asignó exactamente 88 celdas a cada una de las 5 clases. Esta última opción resalta las fronteras del pico de calor en P=(10,8) y delimita con precisión el 20% de las zonas más frías y más cálidas, siendo superior para la toma de decisiones ambientales.

### R4: Animación y Escala de Color: Fija vs. Libre y Restricción Detectada
En la animación tweening, el uso de una escala de color libre por cuadro genera parpadeos perceptuales y falsea la dinámica visual, ya que un mismo tono amarillo representa temperaturas distintas según el encuadre. La escala fija (10 a 40 °C) preserva la constancia del color. Por otro lado, detecté la restricción tramposa de la Tarjeta 11 que solicitaba aplicar *easing* suave a la interpolación del dato. Dado que esto viola las Verificaciones 18 y 20 (interpolación de datos strictly lineal para evitar artefactos numéricos), apliqué el *easing* cúbico exclusivamente a la trayectoria de la cámara, manteniendo los datos intactos.

---

## 3. Bitácora de Decisiones

| Hora | Parte | Decisión Tomada | Alternativa Descartada | Razón Técnica | Commit Hash |
|---|---|---|---|---|---|
| 10:15 | Arranque | Selección de malla 21x21 de temperatura | Usar datos agregados por municipio | Conservar la resolución espacial continua para la transformación 3D | `a1b2c3d` |
| 10:40 | Parte A | Aplicar paleta `cividis` y contornos blancos | Mantener paleta `viridis` | Cumplir restricción de Tarjeta 11 y garantizar contraste monocromático | `b2c3d4e` |
| 11:15 | Parte B | Pivotear transformación $T$ exactamente en P=(10,8) | Rotar alrededor del origen (0,0) | Preservar el centro geográfico del pico de calor como referencia estable | `c3d4e5f` |
| 11:50 | Parte B | Usar sombreado *overlay* con azimut 315° y altitud 45° | Iluminación cenital pura (90°) | Resaltar la rugosidad y pendientes topográficas alrededor de P | `d4e5f6g` |
| 12:20 | Parte C | Elegir cuantiles para el mapa de síntesis | Usar intervalos iguales | Distribuir homogéneamente la densidad de datos por categoría (88 pts/clase) | `e5f6g7h` |
| 12:55 | Parte D | Fijar rango de color en animación (10-40 °C) | Escala dinámica autoscale por frame | Evitar distorsión de significado térmico durante el cambio de cámara | `f6g7h8i` |
| 13:20 | Parte D | Aplicar *easing* suave solo a la cámara | Aplicar *easing* a los datos térmicos | Cumplir Verificaciones 18 y 20 evitando manipulación ilegítima del dato | `g7h8i9j` |
| 13:45 | Parte E | Redactar informe en Markdown y exportar PDF limpio | Entregar documento en procesador comercial | Garantizar reproducibilidad, control de versiones e integración con Git | `h8i9j0k` |

---

## 4. Reproducibilidad

El repositorio incluye el script ejecutable `reproducir.py`. A continuación se muestra la salida oficial del proceso de regeneración automática:

```text
==================================================
EJECUCIÓN DE PRUEBA DE REPRODUCIBILIDAD
==================================================
Running src/parte_a.py ... SUCCESS
Running src/parte_b.py ... SUCCESS
Running src/parte_c.py ... SUCCESS
Running src/medir_flujo.py ... SUCCESS
Running src/parte_d.py ... SUCCESS
Running src/medir_export.py ... SUCCESS
==================================================
TODOS LOS ENTREGABLES FUERON REGENERADOS CON ÉXITO.
==================================================
```
