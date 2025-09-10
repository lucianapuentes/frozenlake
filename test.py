from collections import deque
import heapq

# =========================
# COSTOS
# =========================
def costo_accion(accion, escenario=1):
    if escenario == 1:
        return 1
    if escenario == 2:
        if accion in ["LEFT", "RIGHT"]:
            return 1
        else:
            return 10

def calcular_costo(camino, escenario=1):
    costo = 0
    for (x1, y1), (x2, y2) in zip(camino, camino[1:]):
        if x1 != x2:  # movimiento vertical
            costo += costo_accion("DOWN" if x2 > x1 else "UP", escenario)
        else:  # movimiento horizontal
            costo += costo_accion("RIGHT" if y2 > y1 else "LEFT", escenario)
    return costo

# =========================
# BÚSQUEDAS
# =========================
def reconstruir_camino(padres, objetivo):
    camino = []
    estado = objetivo
    while estado is not None:
        camino.append(estado)
        estado = padres.get(estado, None)
    return list(reversed(camino))

def bfs(mapa, inicio, objetivo, escenario):
    cola = deque([inicio])
    padres = {inicio: None}
    visitados = set([inicio])

    while cola:
        estado = cola.popleft()
        if estado == objetivo:
            camino = reconstruir_camino(padres, objetivo)
            return camino, calcular_costo(camino, escenario)

        for vecino in obtener_vecinos(mapa, estado):
            if vecino not in visitados:
                visitados.add(vecino)
                padres[vecino] = estado
                cola.append(vecino)

    return None, None

def ucs(mapa, inicio, objetivo, escenario):
    frontera = [(0, inicio)]
    padres = {inicio: None}
    costos = {inicio: 0}

    while frontera:
        costo, estado = heapq.heappop(frontera)
        if estado == objetivo:
            camino = reconstruir_camino(padres, objetivo)
            return camino, costo

        for vecino, accion in obtener_vecinos_acciones(mapa, estado):
            nuevo_costo = costo + costo_accion(accion, escenario)
            if vecino not in costos or nuevo_costo < costos[vecino]:
                costos[vecino] = nuevo_costo
                padres[vecino] = estado
                heapq.heappush(frontera, (nuevo_costo, vecino))

    return None, None

# =========================
# MAPA DE PRUEBA
# =========================
def obtener_vecinos_acciones(mapa, estado):
    fila, col = estado
    movimientos = {
        "UP":    (fila - 1, col),
        "DOWN":  (fila + 1, col),
        "LEFT":  (fila, col - 1),
        "RIGHT": (fila, col + 1),
    }
    vecinos = []
    for accion, (f, c) in movimientos.items():
        if 0 <= f < len(mapa) and 0 <= c < len(mapa[0]):
            vecinos.append(((f, c), accion))
    return vecinos

def obtener_vecinos(mapa, estado):
    return [v for v, _ in obtener_vecinos_acciones(mapa, estado)]

# =========================
# EJECUCIÓN
# =========================
mapa = [["F"]*5 for _ in range(5)]
inicio = (0,0)
objetivo = (3,2)  # abajo en la misma columna

camino_bfs, costo_bfs = bfs(mapa, inicio, objetivo, escenario=2)
camino_ucs, costo_ucs = ucs(mapa, inicio, objetivo, escenario=2)

print("BFS camino:", camino_bfs, "costo:", costo_bfs)
print("UCS camino:", camino_ucs, "costo:", costo_ucs)
