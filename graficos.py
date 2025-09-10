import pandas as pd
import matplotlib.pyplot as plt

def graficar_csv(archivo_csv, titulo, columna_y, columna_x="repeticion", guardar=None):
    """
    Genera un gráfico de líneas o de barras a partir de un CSV.
    
    Parámetros:
        archivo_csv (str): ruta del CSV con los resultados.
        titulo (str): título del gráfico.
        columna_y (str): columna del CSV que se quiere graficar (ej: 'tiempo', 'longitud', 'costo').
        columna_x (str): columna del CSV para el eje X (por defecto: 'repeticion').
        guardar (str): ruta para guardar el gráfico (ej: 'grafico.png'). Si es None, solo muestra.
    """
    # Leer CSV
    df = pd.read_csv(archivo_csv)
    
    # Crear gráfico
    plt.figure(figsize=(10, 6))
    plt.plot(df[columna_x], df[columna_y], marker="o", linestyle="-", label=columna_y)
    
    plt.title(titulo)
    plt.xlabel(columna_x.capitalize())
    plt.ylabel(columna_y.capitalize())
    plt.grid(True, linestyle="--", alpha=0.6)
    plt.legend()

    if guardar:
        plt.savefig(guardar, dpi=300)
    plt.show()


def graficar_comparacion(archivos_csv, columna_y, columna_x="repeticion", guardar=None):
    """
    Compara varios algoritmos en un solo gráfico.
    
    Parámetros:
        archivos_csv (dict): diccionario con nombre_algoritmo -> ruta_csv
        columna_y (str): columna que se quiere comparar (ej: 'tiempo')
        columna_x (str): columna para el eje X (por defecto: 'repeticion')
        guardar (str): ruta para guardar el gráfico
    """
    plt.figure(figsize=(10, 6))
    
    for nombre, archivo in archivos_csv.items():
        df = pd.read_csv(archivo)
        plt.plot(df[columna_x], df[columna_y], marker="o", linestyle="-", label=nombre)
    
    plt.title(f"Comparación de algoritmos - {columna_y.capitalize()}")
    plt.xlabel(columna_x.capitalize())
    plt.ylabel(columna_y.capitalize())
    plt.grid(True, linestyle="--", alpha=0.6)
    plt.legend()

    if guardar:
        plt.savefig(guardar, dpi=300)
    plt.show()
    



 # Graficar resultados de un solo algoritmo
graficar_csv("resultados_bfs.csv", "Resultados BFS", "tiempo", guardar="bfs_tiempo.png")
graficar_csv("resultados_bfs.csv", "Longitud caminos BFS", "longitud", guardar="bfs_longitud.png")
 
 # Comparar varios algoritmos
archivos = {
     "BFS": "resultados_bfs.csv",
     "DFS": "resultados_dfs.csv",
     "UCS": "resultados_ucs.csv",
     "A*": "resultados_astar.csv"
 }
graficar_comparacion(archivos, "tiempo", guardar="comparacion_tiempos.png")
graficar_comparacion(archivos, "longitud", guardar="comparacion_longitud.png")
