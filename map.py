import random
import numpy as np

def generate_random_map_custom(size=8, p=0.8):
    """
    Genera un mapa aleatorio para FrozenLake.
    
    Parámetros:
        size (int): tamaño de la grilla (size x size).
        p (float): probabilidad de que una celda sea hielo 'F'.
    
    Retorna:
        List[str]: lista de strings que representan el mapa.
    """
    # Generar toda la grilla con 'F' (hielo) y 'H' (agujeros)
    grid = [
        ["F" if random.random() < p else "H" for _ in range(size)]
        for _ in range(size)
    ]
    
    # Elegir posición inicial aleatoria para el agente
    start_x, start_y = random.randrange(size), random.randrange(size)
    grid[start_x][start_y] = "S"
    
    # Elegir posición distinta para el objetivo
    goal_x, goal_y = start_x, start_y
    while (goal_x, goal_y) == (start_x, start_y):
        goal_x, goal_y = random.randrange(size), random.randrange(size)
    grid[goal_x][goal_y] = "G"
    
    # Convertir a lista de strings como espera Gymnasium
    map_custom = ["".join(row) for row in grid]
    
    return map_custom
