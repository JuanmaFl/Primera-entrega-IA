import heapq

# Clase Node
class Node:
    def __init__(self, state, parent=None, action=None, path_cost=0):
        self.state = state
        self.parent = parent
        self.action = action
        self.path_cost = path_cost

    def __lt__(self, other):
        return (self.path_cost + heuristics.get(self.state, float('inf'))) < (other.path_cost + heuristics.get(other.state, float('inf')))

# Expansión de nodos
def expand(problem, node):
    children = []
    for action in problem.actions(node.state):
        result_state = problem.result(node.state, action)
        cost = problem.action_cost(node.state, action, result_state)
        child = Node(state=result_state, parent=node, action=action, path_cost=node.path_cost + cost)
        children.append(child)
    return children

# Clase Problem
class Problem:
    def __init__(self, initial, goal, actions, result, action_cost, is_goal):
        self.initial = initial
        self.goal = goal
        self.actions = actions
        self.result = result
        self.action_cost = action_cost
        self.is_goal = is_goal

# Algoritmo A* Search
def best_first_search(problem, f):
    node = Node(state=problem.initial)
    frontier = [(f(node), node)]
    heapq.heapify(frontier)
    reached = {problem.initial: node}

    while frontier:
        _, node = heapq.heappop(frontier)
        if problem.is_goal(node.state):
            return node

        for child in expand(problem, node):
            s = child.state
            if s not in reached or child.path_cost < reached[s].path_cost:
                reached[s] = child
                heapq.heappush(frontier, (f(child), child))

    return None

# Funciones auxiliares
def result(state, action):
    return action

def action_cost(state, action, result):
    return action_costs.get((state, action), float('inf'))

def is_goal(state):
    return state == goal

# Función f(n) para A*
def f(node):
    return node.path_cost + heuristics.get(node.state, float('inf'))

# Datos del problema
initial = 'Arad'
goal = 'Bucharest'

actions = {
    'Arad': ['Zerind', 'Sibiu', 'Timisoara'],
    'Zerind': ['Oradea', 'Arad'],
    'Oradea': ['Sibiu', 'Zerind'],
    'Sibiu': ['Fagaras', 'Rimnicu Vilcea', 'Oradea', 'Arad'],
    'Timisoara': ['Lugoj', 'Arad'],
    'Lugoj': ['Timisoara', 'Mehadia'],
    'Mehadia': ['Lugoj', 'Drobeta'],
    'Drobeta': ['Mehadia', 'Craiova'],
    'Craiova': ['Drobeta', 'Pitesti', 'Rimnicu Vilcea'],
    'Rimnicu Vilcea': ['Sibiu', 'Craiova', 'Pitesti'],
    'Fagaras': ['Sibiu', 'Bucharest'],
    'Pitesti': ['Rimnicu Vilcea', 'Craiova', 'Bucharest'],
    'Bucharest': ['Fagaras', 'Pitesti']
}

action_costs = {
    ('Arad', 'Zerind'): 75,
    ('Arad', 'Sibiu'): 140,
    ('Arad', 'Timisoara'): 118,
    ('Zerind', 'Oradea'): 71,
    ('Zerind', 'Arad'): 75,
    ('Oradea', 'Sibiu'): 151,
    ('Oradea', 'Zerind'): 71,
    ('Sibiu', 'Fagaras'): 99,
    ('Sibiu', 'Rimnicu Vilcea'): 80,
    ('Sibiu', 'Oradea'): 151,
    ('Sibiu', 'Arad'): 140,
    ('Timisoara', 'Lugoj'): 111,
    ('Timisoara', 'Arad'): 118,
    ('Lugoj', 'Timisoara'): 111,
    ('Lugoj', 'Mehadia'): 70,
    ('Mehadia', 'Lugoj'): 70,
    ('Mehadia', 'Drobeta'): 75,
    ('Drobeta', 'Mehadia'): 75,
    ('Drobeta', 'Craiova'): 120,
    ('Craiova', 'Drobeta'): 120,
    ('Craiova', 'Pitesti'): 138,
    ('Craiova', 'Rimnicu Vilcea'): 146,
    ('Rimnicu Vilcea', 'Sibiu'): 80,
    ('Rimnicu Vilcea', 'Craiova'): 146,
    ('Rimnicu Vilcea', 'Pitesti'): 97,
    ('Fagaras', 'Sibiu'): 99,
    ('Fagaras', 'Bucharest'): 211,
    ('Pitesti', 'Rimnicu Vilcea'): 97,
    ('Pitesti', 'Craiova'): 138,
    ('Pitesti', 'Bucharest'): 101,
    ('Bucharest', 'Fagaras'): 211,
    ('Bucharest', 'Pitesti'): 101
}

heuristics = {
    'Arad': 366, 'Zerind': 374, 'Oradea': 380, 'Sibiu': 253,
    'Timisoara': 329, 'Lugoj': 244, 'Mehadia': 241, 'Drobeta': 242,
    'Craiova': 160, 'Rimnicu Vilcea': 193, 'Fagaras': 178,
    'Pitesti': 98, 'Bucharest': 0
}

# Definición del problema
problem = Problem(initial, goal, lambda s: actions.get(s, []), result, action_cost, is_goal)

# Ejecución del algoritmo
solution = best_first_search(problem, f)

# Mostrar la solución
if solution:
    path = []
    while solution:
        path.append(solution.state)
        solution = solution.parent
    path.reverse()
    print("Solution path:", path)
else:
    print("No solution found")