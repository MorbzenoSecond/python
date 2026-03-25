import re
import os

from errores import BIBLIOTECA_DE_PROBLEMAS

def analizar_proyecto(ruta_proyecto):
    hallazgos = []
    ignore_dirs = {'.git', '.venv', '__pychache__', 'node_modules', '.env', 'venv', 'env', 'virtualenv', 'dist', 'build', 'migrations', 'rules.py', 'errores.py'}
    for root, dirs, files in os.walk(ruta_proyecto):
        dirs[:] = [d for d in dirs if d not in ignore_dirs]
        for file in files:
            if file.endswith('.py') and file not in ignore_dirs:
                ruta_archivo = os.path.join(root, file)
                try:
                  hallazgos_archivo = analizar_lineas(ruta_archivo)
                  hallazgos.extend(hallazgos_archivo)
                except Exception as e:
                    print(f"No se pudo analizar {file}: {e}")
    return hallazgos

def analizar_lineas(ruta_archivos):
    hallazgos = []
    with open(ruta_archivos, 'r', encoding='utf-8') as f:
        for num_linea, contenido in enumerate(f,1):
            if contenido.strip().startswith("#"):
                continue
            for regla, datos in BIBLIOTECA_DE_PROBLEMAS.items():
                if re.search(datos["patron"], contenido):
                    hallazgos.append({
                        "archivo": os.path.abspath(ruta_archivos),
                        "linea": num_linea,
                        "error" : datos["mensaje"],
                        "severidad": datos["severidad"],
                        "fix": datos["sugerencia"]
                    })
                    
    return hallazgos