#!/usr/bin/env python3
"""
metro_search.py

Implementa el grafo de la red de metro, Node/Problem, BFS y IDS.
Mide tiempo de ejecución y memoria (peak) usando time y tracemalloc.
Busca la ruta entre A y J y compara ambos algoritmos.
"""

import time
import tracemalloc
from collections import deque
from typing import List, Dict, Optional, Tuple, Set

# --------------------------
# Grafo de la red de metro
# --------------------------
METRO_GRAPH: Dict[str, List[str]] = {
    'A': ['B', 'C'],
    'B': ['A', 'D', 'E'],
    'C': ['A', 'F'],
    'D': ['B', 'G'],
    'E': ['B', 'H', 'I'],
    'F': ['C', 'J'],
    'G': ['D'],
    'H': ['E'],
    'I': ['E', 'J'],
    'J': ['F', 'I']
}

# --------------------------
# Clases Node y Problem
# --------------------------
class Node:
    def __init__(self, state: str, parent: Optional['Node'] = None, action: Optional[str] = None, depth: int = 0):
        self.state = state
        self.parent = parent
        self.action = action
        self.depth = depth

    def path(self) -> List[str]:
        """Reconstruye el camino de la raíz a este nodo (lista de estados)."""
        node, p = self, []
        while node:
            p.append(node.state)
            node = node.parent
        return list(reversed(p))

class Problem:
    def __init__(self, graph: Dict[str, List[str]], initial: str, goal: str):
        self.graph = graph
        self.initial = initial
        self.goal = goal

    def actions(self, state: str) -> List[str]:
        return list(self.graph.get(state, []))

    def result(self, state: str, action: str) -> str:
        # En este grafo una acción es moverse a una estación vecina
        return action

    def goal_test(self, state: str) -> bool:
        return state == self.goal

# --------------------------
# Breadth-First Search (BFS)
# --------------------------
def bfs(problem: Problem) -> Tuple[Optional[List[str]], int]:
    """BFS que devuelve (camino, nodos_expandidos)."""
    start = Node(problem.initial)
    if problem.goal_test(start.state):
        return start.path(), 0

    frontier = deque([start])
    explored: Set[str] = set([start.state])
    nodes_expanded = 0

    while frontier:
        node = frontier.popleft()
        nodes_expanded += 1

        for action in problem.actions(node.state):
            child_state = problem.result(node.state, action)
            if child_state not in explored:
                child = Node(child_state, parent=node, action=action, depth=node.depth + 1)
                if problem.goal_test(child.state):
                    return child.path(), nodes_expanded
                explored.add(child_state)
                frontier.append(child)

    return None, nodes_expanded

# --------------------------
# Depth-Limited DFS (helper)
# --------------------------
def depth_limited_dfs(problem: Problem, limit: int) -> Tuple[Optional[List[str]], int]:
    """DFS con límite de profundidad. Devuelve (camino, nodos_expandidos) o (None, nodes)."""
    nodes_expanded = 0

    def recursive_dls(node: Node, limit: int, path_set: Set[str]) -> Tuple[Optional[Node], int]:
        nonlocal nodes_expanded
        nodes_expanded += 1

        if problem.goal_test(node.state):
            return node, nodes_expanded

        if limit == 0:
            return None, nodes_expanded

        for action in problem.actions(node.state):
            child_state = problem.result(node.state, action)
            if child_state in path_set:
                continue  # evita ciclos en la rama actual
            child = Node(child_state, parent=node, action=action, depth=node.depth + 1)
            path_set.add(child_state)
            found, _ = recursive_dls(child, limit - 1, path_set)
            if found:
                return found, nodes_expanded
            path_set.remove(child_state)
        return None, nodes_expanded

    root = Node(problem.initial)
    return_node, nodes = recursive_dls(root, limit, set([problem.initial]))
    return (return_node.path(), nodes) if return_node else (None, nodes)

# --------------------------
# Iterative Deepening Search (IDS)
# --------------------------
def ids(problem: Problem, max_depth: int = 50) -> Tuple[Optional[List[str]], int]:
    """
    IDS: incrementa la profundidad límite desde 0 hasta max_depth.
    Devuelve el primer camino encontrado y el total de nodos expandidos (acumulado).
    """
    total_nodes = 0
    for depth in range(max_depth + 1):
        path, nodes = depth_limited_dfs(problem, depth)
        total_nodes += nodes
        if path is not None:
            return path, total_nodes
    return None, total_nodes

# --------------------------
# Utilidades para medir tiempo y memoria
# --------------------------
def measure_search(search_fn, problem: Problem) -> Dict:
    """
    Ejecuta search_fn(problem) midiendo tiempo y memoria.
    search_fn debe devolver (path, nodes_expanded).
    Resultado: dict con keys: path, nodes_expanded, time_s, memory_peak_bytes
    """
    tracemalloc.start()
    t0 = time.perf_counter()
    path, nodes_expanded = search_fn(problem)
    t1 = time.perf_counter()
    current, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    return {
        'path': path,
        'nodes_expanded': nodes_expanded,
        'time_s': t1 - t0,
        'memory_peak_bytes': peak
    }

# --------------------------
# Ejecución principal y comparación
# --------------------------
def main():
    problem = Problem(METRO_GRAPH, initial='A', goal='J')

    print("Buscando ruta desde A hasta J en la red de metro...\n")

    print("==> Ejecutando BFS...")
    res_bfs = measure_search(bfs, problem)
    print(f"BFS: path={res_bfs['path']}, nodes_expanded={res_bfs['nodes_expanded']}, "
          f"time={res_bfs['time_s']:.6f}s, memory_peak={res_bfs['memory_peak_bytes']} bytes")

    print("\n==> Ejecutando IDS...")
    # Para IDS usamos wrapper que tiene la misma signatura que bfs
    def ids_wrapper(p: Problem):
        return ids(p, max_depth=20)
    res_ids = measure_search(ids_wrapper, problem)
    print(f"IDS: path={res_ids['path']}, nodes_expanded={res_ids['nodes_expanded']}, "
          f"time={res_ids['time_s']:.6f}s, memory_peak={res_ids['memory_peak_bytes']} bytes")

    # Interpretación rápida
    print("\n--- Interpretación rápida ---")
    if res_bfs['path'] and res_ids['path']:
        print(f"Longitud (nº paradas) BFS: {len(res_bfs['path']) - 1}")
        print(f"Longitud (nº paradas) IDS: {len(res_ids['path']) - 1}")
    else:
        print("Al menos un algoritmo no encontró solución (improbable en este grafo).")

if __name__ == "__main__":
    main()