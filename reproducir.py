import subprocess
import sys

scripts = [
    "src/parte_a.py",
    "src/parte_b.py",
    "src/parte_c.py",
    "src/medir_flujo.py",
    "src/parte_d.py",
    "src/medir_export.py"
]

print("==================================================")
print("INICIANDO REPRODUCCIÓN AUTOMÁTICA DEL EXAMEN")
print("==================================================")

for script in scripts:
    print(f"Ejecutando {script} ... ", end="")
    res = subprocess.run([sys.executable, script], capture_output=True, text=True)
    if res.returncode == 0:
        print("ÉXITO")
    else:
        print("ERROR")
        print(res.stderr)
        sys.exit(1)

print("==================================================")
print("REPRODUCCIÓN COMPLETADA. TODOS LOS ARCHIVOS EN salidas/ HAN SIDO REGENERADOS.")
print("==================================================")
