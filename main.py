import random
import heapq
from collections import deque
import csv

# =========================================================
# FUNCIONES DE ENTORNO
# =========================================================
def generate_random_map(size=10, p=0.8):
    """Genera un mapa aleatorio con inicio (S) y objetivo (G)."""
    grid = [["F" if random.random() < p else "H" for _ in range(size)] for _ in range(size)]
    sx, sy = random.randrange(size), random.randrange(size)
    grid[sx][sy] = "S"
    gx, gy = sx, sy
    while (gx, gy) == (sx, sy):
        gx, gy = random.randrange(size), random.randrange(size)
    grid[gx][gy] = "G"
    return grid, (sx, sy), (gx, gy)
def obtener_vecinos_acciones(mapa, estado):
    filas, columnas = len(mapa), len(mapa[0])
    fila, col = estado
    vecinos = []

    movimientos = {
        "UP": (-1, 0),
        "DOWN": (1, 0),
        "LEFT": (0, -1),
        "RIGHT": (0, 1)
    }

    for accion, (df, dc) in movimientos.items():
        nf, nc = fila + df, col + dc
        if 0 <= nf < filas and 0 <= nc < columnas and mapa[nf][nc] != "H":
            vecinos.append(((nf, nc), accion))  #devuelve estado + acción

    return vecinos


def obtener_vecinos(mapa, estado):
    """Versión que devuelve solo coordenadas de vecinos alcanzables."""
    return [v for v, _ in obtener_vecinos_acciones(mapa, estado)]

# =========================================================
# FUNCIONES DE COSTO Y HEURÍSTICA
# =========================================================
def costo_accion(accion, escenario=1):
    if escenario == 1:
        return 1
    if escenario == 2:
        if accion in ["LEFT", "RIGHT"]:
            return 1
        else:
            return 10
def calcular_costo_transicion(mapa, actual, vecino, escenario):
    """
    Calcula el costo de moverse de un estado actual a un vecino.
    
    actual: (fila, columna)
    vecino: (fila, columna)
    escenario: 1 o 2
    """
    fila_act, col_act = actual
    fila_vec, col_vec = vecino

    if escenario == 1:
        return 1  # todos los movimientos cuestan lo mismo

    elif escenario == 2:
        # Movimiento horizontal (misma fila → izquierda o derecha)
        if fila_act == fila_vec:
            return 1
        # Movimiento vertical (misma columna → arriba o abajo)
        elif col_act == col_vec:
            return 10

    # fallback por si hay algún error
    return 1


def heuristica(nodo, objetivo, escenario=1):
    dx = abs(nodo[0] - objetivo[0])
    dy = abs(nodo[1] - objetivo[1])
    if escenario == 1:
        return dx + dy
    if escenario == 2:
        return dx * 10 + dy * 1

def calcular_costo(mapa, camino, escenario):
    """Recalcula el costo real de un camino según el escenario."""
    if not camino:
        return None
    costo_total = 0
    for (x1, y1), (x2, y2) in zip(camino[:-1], camino[1:]):
        if x2 == x1 - 1 and y2 == y1: accion = "UP"
        elif x2 == x1 + 1 and y2 == y1: accion = "DOWN"
        elif x2 == x1 and y2 == y1 - 1: accion = "LEFT"
        elif x2 == x1 and y2 == y1 + 1: accion = "RIGHT"
        else: continue
        costo_total += costo_accion(accion, escenario)
    return costo_total


# =========================================================
# ALGORITMOS DE BÚSQUEDA
# =========================================================
MAX_PASOS = 1000
def reconstruir_camino(padres, objetivo):
    camino = []
    estado = objetivo
    while estado is not None:
        camino.append(estado)
        estado = padres.get(estado, None)
    camino.reverse()
    return camino

def busqueda_aleatoria(mapa, inicio, objetivo, escenario, max_pasos=MAX_PASOS):
    fila, col = inicio
    camino = [inicio]
    for _ in range(max_pasos):
        if (fila, col) == objetivo:
            return camino, calcular_costo(mapa, camino, escenario)
        vecinos = obtener_vecinos(mapa, (fila, col))
        if not vecinos:
            return None, None
        fila, col = random.choice(vecinos)
        camino.append((fila, col))
    return None, None

def bfs(mapa, inicio, objetivo, escenario, max_pasos=MAX_PASOS):
    cola = deque([inicio])
    padres = {inicio: None}
    visitados = set([inicio])

    while cola:
        estado = cola.popleft()
        if estado == objetivo:
            camino = reconstruir_camino(padres, objetivo)
            if len(camino) > max_pasos:
                return None, None
            return camino, calcular_costo(mapa, camino, escenario)

        for vecino in obtener_vecinos(mapa, estado):
            if vecino not in visitados:
                visitados.add(vecino)
                padres[vecino] = estado
                cola.append(vecino)

    return None, None

def dfs(mapa, inicio, objetivo, escenario, limite=None, max_pasos=MAX_PASOS):
    pila = [(inicio, 0)]
    padres = {inicio: None}
    visitados = set([inicio])

    while pila:
        estado, prof = pila.pop()

        if prof > max_pasos:
            return None, None
        if limite is not None and prof > limite:
            return None, None
        if estado == objetivo:
            camino = reconstruir_camino(padres, objetivo)
            return camino, calcular_costo(mapa, camino, escenario)

        for vecino in obtener_vecinos(mapa, estado):
            if vecino not in visitados:
                visitados.add(vecino)
                padres[vecino] = estado
                pila.append((vecino, prof + 1))

    return None, None
import heapq

def ucs(mapa, inicio, objetivo, escenario, max_pasos=1000):
    frontera = [(0, inicio, [inicio])]  # (costo acumulado, estado, camino)
    visitados = {}

    while frontera:
        costo, estado, camino = heapq.heappop(frontera)

        # Si ya visitamos este estado con un costo menor o igual, lo ignoramos
        if estado in visitados and visitados[estado] <= costo:
            continue
        visitados[estado] = costo

        # Si llegamos al objetivo → retornamos camino y costo
        if estado == objetivo:
            if len(camino) > max_pasos:
                return None, None
            return camino, costo

        # Expandir vecinos
        for vecino in obtener_vecinos(mapa, estado):
            nuevo_costo = costo + calcular_costo_transicion(mapa, estado, vecino, escenario)
            heapq.heappush(frontera, (nuevo_costo, vecino, camino + [vecino]))

    return None, None



def a_star(mapa, inicio, objetivo, escenario=1, max_pasos=MAX_PASOS):
    frontera = [(heuristica(inicio, objetivo, escenario), 0, inicio)]
    padres = {inicio: None}
    costos = {inicio: 0}

    while frontera:
        f, g, estado = heapq.heappop(frontera)
        if estado == objetivo:
            camino = reconstruir_camino(padres, objetivo)
            if len(camino) > max_pasos:
                return None, None
            return camino, g

        for vecino, accion in obtener_vecinos_acciones(mapa, estado):
            nuevo_g = g + costo_accion(accion, escenario)
            if vecino not in costos or nuevo_g < costos[vecino]:
                costos[vecino] = nuevo_g
                padres[vecino] = estado
                f = nuevo_g + heuristica(vecino, objetivo, escenario)
                heapq.heappush(frontera, (f, nuevo_g, vecino))

    return None, None

# =========================================================
# GUARDAR CSV
# =========================================================
def guardar_csv(nombre_archivo, datos):
    with open(nombre_archivo, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["Repeticion", "Tamano", "Probabilidad", "Escenario", "Exito", "Costo", "Pasos"])
        writer.writerows(datos)

# =========================================================
# CORRER EXPERIMENTOS
# =========================================================
def correr_experimentos(size=100, p=0.92, repeticiones=30):
    escenarios = [1, 2]
    algoritmos = {
        "Aleatoria": lambda m, i, g, e: busqueda_aleatoria(m, i, g, e),
        "BFS": lambda m, i, g, e: bfs(m, i, g, e),
        "DFS": lambda m, i, g, e: dfs(m, i, g, e),
        "DFS50": lambda m, i, g, e: dfs(m, i, g, e, 50),
        "DFS75": lambda m, i, g, e: dfs(m, i, g, e, 75),
        "DFS100": lambda m, i, g, e: dfs(m, i, g, e, 100),
        "UCS": lambda m, i, g, e: ucs(m, i, g, e),
        "A_estrella": lambda m, i, g, e: a_star(m, i, g, e),
    }

    resultados = {alg: [] for alg in algoritmos}

    for escenario in escenarios:
        for run in range(repeticiones):
            mapa, inicio, objetivo = generate_random_map(size, p)
            for nombre, funcion in algoritmos.items():
                camino, costo = funcion(mapa, inicio, objetivo, escenario)
                exito = 1 if camino else 0
                pasos = len(camino) if camino else None

                # Para BFS y DFS recalculamos el costo real
                if nombre in ["BFS", "DFS", "DFS50", "DFS75", "DFS100", "Aleatoria"]:
                    costo_real = calcular_costo(mapa, camino, escenario) if camino else None
                else:  # UCS y A*
                    costo_real = costo

                resultados[nombre].append([
                    run+1, size, p, escenario, exito, costo_real, pasos
                ])


    for nombre, datos in resultados.items():
        guardar_csv(f"{nombre}_resultados.csv", datos)

# =========================================================
# MAIN
# =========================================================
if __name__ == "__main__":
    #correr_experimentos(size=100, p=0.92, repeticiones=30)
    #print("Experimentos completados. CSV generados por algoritmo.")
    mapa = [
    ['F', 'F', 'F'],
    ['F', 'H', 'F'],
    ['F', 'F', 'F']
    ]
    inicio = (0,0)
    objetivo = (2,2)

    camino_bfs, costo_bfs = bfs(mapa, inicio, objetivo, escenario=2)
    camino_ucs, costo_ucs = ucs(mapa, inicio, objetivo, escenario=2)

    print("BFS:", camino_bfs, "costo:", costo_bfs)
print("UCS:", camino_ucs, "costo:", costo_ucs)

