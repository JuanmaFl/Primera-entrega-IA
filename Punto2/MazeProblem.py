import heapq

# ------------------------------
# Representación del laberinto
# ------------------------------
# 0 = camino libre
# 1 = pared
# 2 = obstáculo adicional (arena, agua, etc.) con más costo
maze_original = [
    [0, 0, 0, 1, 0],
    [1, 1, 0, 1, 0],
    [0, 0, 0, 0, 0],
    [0, 1, 1, 1, 0],
    [0, 0, 0, 1, 0]
]

start = (0, 0)  # posición inicial
goal = (4, 4)   # objetivo

# ------------------------------
# Función de vecinos válidos
# ------------------------------
def get_neighbors(pos, maze):
    neighbors = []
    x, y = pos
    moves = [(-1,0), (1,0), (0,-1), (0,1)]
    for dx, dy in moves:
        nx, ny = x + dx, y + dy
        if 0 <= nx < len(maze) and 0 <= ny < len(maze[0]):
            if maze[nx][ny] != 1:  # no es pared
                neighbors.append((nx, ny))
    return neighbors

# ------------------------------
# Heurística (Manhattan)
# ------------------------------
def heuristic(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])

# ------------------------------
# A* con función de costo modificable
# ------------------------------
def a_star_search(maze, start, goal, cost_function):
    frontier = []
    heapq.heappush(frontier, (0, start))
    came_from = {start: None}
    cost_so_far = {start: 0}

    while frontier:
        _, current = heapq.heappop(frontier)

        if current == goal:
            break

        for next in get_neighbors(current, maze):
            new_cost = cost_so_far[current] + cost_function(maze, next)
            if next not in cost_so_far or new_cost < cost_so_far[next]:
                cost_so_far[next] = new_cost
                priority = new_cost + heuristic(goal, next)
                heapq.heappush(frontier, (priority, next))
                came_from[next] = current

    # Reconstruir camino
    path = []
    current = goal
    while current:
        path.append(current)
        current = came_from.get(current)
    path.reverse()
    return path, cost_so_far.get(goal, float('inf'))

# ------------------------------
# Funciones de costo
# ------------------------------
def uniform_cost(maze, pos):
    return 1  # cada paso cuesta lo mismo

def terrain_cost(maze, pos):
    if maze[pos[0]][pos[1]] == 2:
        return 5  # terreno difícil
    return 1

# ------------------------------
# Ejecución parte 1: Laberinto original
# ------------------------------
path1, cost1 = a_star_search(maze_original, start, goal, uniform_cost)
print("Ruta (costo uniforme):", path1)
print("Costo total:", cost1)

# ------------------------------
# Ejecución parte 2: Con costo modificado
# ------------------------------
# Creamos un laberinto con obstáculos adicionales
maze_obstaculos = [
    [0, 2, 0, 1, 0],
    [1, 1, 0, 1, 0],
    [0, 0, 2, 0, 0],
    [0, 1, 1, 1, 0],
    [0, 0, 0, 1, 0]
]

path2, cost2 = a_star_search(maze_obstaculos, start, goal, terrain_cost)
print("Ruta (costo con terreno difícil):", path2)
print("Costo total:", cost2)

# ------------------------------
# Ejecución parte 3: Múltiples salidas
# ------------------------------
goals = [(4, 4), (0, 4)]  # dos posibles salidas

def a_star_multiple_goals(maze, start, goals, cost_function):
    best_goal = None
    best_path = None
    best_cost = float('inf')
    for g in goals:
        path, cost = a_star_search(maze, start, g, cost_function)
        if cost < best_cost:
            best_cost = cost
            best_goal = g
            best_path = path
    return best_goal, best_path, best_cost

best_goal, best_path, best_cost = a_star_multiple_goals(maze_original, start, goals, uniform_cost)
print("Mejor salida encontrada:", best_goal)
print("Ruta:", best_path)
print("Costo:", best_cost)

# ------------------------------
# Ejecución parte 4: Laberinto grande con limitaciones
# ------------------------------
maze_big = [
    [0]*10 for _ in range(10)
]
# añadimos paredes y obstáculos
for i in range(3, 8):
    maze_big[i][5] = 1  # pared
maze_big[2][2] = 2
maze_big[6][7] = 2

big_start = (0, 0)
big_goal = (9, 9)
path_big, cost_big = a_star_search(maze_big, big_start, big_goal, terrain_cost)
print("Ruta en laberinto grande:", path_big)
print("Costo total:", cost_big)
import heapq

# ------------------------------
# Representación del laberinto
# ------------------------------
# 0 = camino libre
# 1 = pared
# 2 = obstáculo adicional (arena, agua, etc.) con más costo
maze_original = [
    [0, 0, 0, 1, 0],
    [1, 1, 0, 1, 0],
    [0, 0, 0, 0, 0],
    [0, 1, 1, 1, 0],
    [0, 0, 0, 1, 0]
]

start = (0, 0)  # posición inicial
goal = (4, 4)   # objetivo

# ------------------------------
# Función de vecinos válidos
# ------------------------------
def get_neighbors(pos, maze):
    neighbors = []
    x, y = pos
    moves = [(-1,0), (1,0), (0,-1), (0,1)]
    for dx, dy in moves:
        nx, ny = x + dx, y + dy
        if 0 <= nx < len(maze) and 0 <= ny < len(maze[0]):
            if maze[nx][ny] != 1:  # no es pared
                neighbors.append((nx, ny))
    return neighbors

# ------------------------------
# Heurística (Manhattan)
# ------------------------------
def heuristic(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])

# ------------------------------
# A* con función de costo modificable
# ------------------------------
def a_star_search(maze, start, goal, cost_function):
    frontier = []
    heapq.heappush(frontier, (0, start))
    came_from = {start: None}
    cost_so_far = {start: 0}

    while frontier:
        _, current = heapq.heappop(frontier)

        if current == goal:
            break

        for next in get_neighbors(current, maze):
            new_cost = cost_so_far[current] + cost_function(maze, next)
            if next not in cost_so_far or new_cost < cost_so_far[next]:
                cost_so_far[next] = new_cost
                priority = new_cost + heuristic(goal, next)
                heapq.heappush(frontier, (priority, next))
                came_from[next] = current

    # Reconstruir camino
    path = []
    current = goal
    while current:
        path.append(current)
        current = came_from.get(current)
    path.reverse()
    return path, cost_so_far.get(goal, float('inf'))

# ------------------------------
# Funciones de costo
# ------------------------------
def uniform_cost(maze, pos):
    return 1  # cada paso cuesta lo mismo

def terrain_cost(maze, pos):
    if maze[pos[0]][pos[1]] == 2:
        return 5  # terreno difícil
    return 1

# ------------------------------
# Ejecución parte 1: Laberinto original
# ------------------------------
path1, cost1 = a_star_search(maze_original, start, goal, uniform_cost)
print("Ruta (costo uniforme):", path1)
print("Costo total:", cost1)

# ------------------------------
# Ejecución parte 2: Con costo modificado
# ------------------------------
# Creamos un laberinto con obstáculos adicionales
maze_obstaculos = [
    [0, 2, 0, 1, 0],
    [1, 1, 0, 1, 0],
    [0, 0, 2, 0, 0],
    [0, 1, 1, 1, 0],
    [0, 0, 0, 1, 0]
]

path2, cost2 = a_star_search(maze_obstaculos, start, goal, terrain_cost)
print("Ruta (costo con terreno difícil):", path2)
print("Costo total:", cost2)

# ------------------------------
# Ejecución parte 3: Múltiples salidas
# ------------------------------
goals = [(4, 4), (0, 4)]  # dos posibles salidas

def a_star_multiple_goals(maze, start, goals, cost_function):
    best_goal = None
    best_path = None
    best_cost = float('inf')
    for g in goals:
        path, cost = a_star_search(maze, start, g, cost_function)
        if cost < best_cost:
            best_cost = cost
            best_goal = g
            best_path = path
    return best_goal, best_path, best_cost

best_goal, best_path, best_cost = a_star_multiple_goals(maze_original, start, goals, uniform_cost)
print("Mejor salida encontrada:", best_goal)
print("Ruta:", best_path)
print("Costo:", best_cost)

# ------------------------------
# Ejecución parte 4: Laberinto grande con limitaciones
# ------------------------------
maze_big = [
    [0]*10 for _ in range(10)
]
# añadimos paredes y obstáculos
for i in range(3, 8):
    maze_big[i][5] = 1  # pared
maze_big[2][2] = 2
maze_big[6][7] = 2

big_start = (0, 0)
big_goal = (9, 9)
path_big, cost_big = a_star_search(maze_big, big_start, big_goal, terrain_cost)
print("Ruta en laberinto grande:", path_big)
print("Costo total:", cost_big)