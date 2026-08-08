import os
import ast

def analizar_carpeta(ruta_carpeta):
    # Verificamos que la ruta exista
    if not os.path.exists(ruta_carpeta):
        print(f"Error: La ruta '{ruta_carpeta}' no existe.")
        return

    # Métrica 1: Número de archivos .py
    archivos_py = [f for f in os.listdir(ruta_carpeta) if f.endswith('.py')]
    total_archivos = len(archivos_py)

    total_clases_proyecto = 0
    total_lineas_proyecto = 0

    print("=" * 50)
    print(f"   REPORTE DE MÉTRICAS DE CÓDIGO FUENTE")
    print("=" * 50)
    print(f"Ruta analizada: {os.path.abspath(ruta_carpeta)}")
    print(f"1. Total de archivos .py encontrados: {total_archivos}\n")
    print("-" * 50)

    for archivo in archivos_py:
        ruta_completa = os.path.join(ruta_carpeta, archivo)

        # Métrica 4: Número de líneas de código (LOC)
        with open(ruta_completa, 'r', encoding='utf-8') as f:
            lineas = f.readlines()
            loc_archivo = len(lineas)
            total_lineas_proyecto += loc_archivo

        # Analizamos la estructura AST (Árbol de Sintaxis Abstracta) para clases y métodos
        with open(ruta_completa, 'r', encoding='utf-8') as f:
            contenido = f.read()

        tryCluster = ast.parse(contenido)
        # Métrica 2: Clases por archivo
        clases = [nodo for nodo in ast.walk(tryCluster) if isinstance(nodo, ast.ClassDef)]
        total_clases_proyecto += len(clases)

        print(f"📄 Archivo: {archivo}")
        print(f"   • Líneas de código (LOC): {loc_archivo}")
        print(f"   • Clases encontradas: {len(clases)}")

        # Métrica 3: Métodos por clase
        if clases:
            for cls in clases:
                metodos = [nodo for nodo in cls.body if isinstance(nodo, ast.FunctionDef)]
                print(f"     └─ Clase '{cls.name}': {len(metodos)} método(s)")
        else:
            print("     └─ (No se detectaron clases en este archivo)")
        
        print("-" * 50)

    print("\n" + "=" * 50)
    print("RESUMEN GENERAL DEL PROYECTO")
    print("=" * 50)
    print(f" Total de archivos analizables: {total_archivos}")
    print(f" Total de líneas de código (LOC): {total_lineas_proyecto}")
    print(f" Total de clases definidas: {total_clases_proyecto}")
    print("=" * 50)

# --- EJECUCIÓN ---
# Reemplaza 'mi_proyecto_poo' por la ruta de tu carpeta
ruta = "proyecto_poo" 
analizar_carpeta(ruta)
