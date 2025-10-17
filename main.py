import config               # Para obtener NOMBRE_ARCHIVO
from analizador import analizador_lexico # Para obtener la función de análisis

def procesar_archivo(nombre_archivo):
    """Lector y Controlador principal del programa."""
    print("--- INICIO DEL ANÁLISIS LÉXICO ---")
    
    # Aquí usamos nombre_archivo, que será config.NOMBRE_ARCHIVO
    try:
        with open(nombre_archivo, 'r', encoding='utf-8') as archivo:
            for linea in archivo:
                sentencia = linea.strip()
                if not sentencia:
                    continue

                print("\n" + "="*50)
                print(f"Sentencia:{sentencia}")
                print("Clasificación:")
                
                # La llamada a analizador_lexico() ahora funciona
                tokens_clasificados = analizador_lexico(sentencia)
                
                for token, clasificacion in tokens_clasificados:
                    print(f"{token:<8} → {clasificacion}")

    except FileNotFoundError:
        print(f"\nERROR: No se encontró el archivo '{nombre_archivo}'.")
    
    print("\n--- FIN DEL ANÁLISIS LÉXICO ---")

if __name__ == "__main__":
    # Al ejecutar main.py, pasamos el valor de config.NOMBRE_ARCHIVO a la función.
    procesar_archivo(config.NOMBRE_ARCHIVO)