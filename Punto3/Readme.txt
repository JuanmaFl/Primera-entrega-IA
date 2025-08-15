# Ejercicio 3 – Navegación en una Red de Metro

Este ejercicio implementa dos algoritmos de búsqueda (**BFS** e **IDS**) para encontrar la ruta más corta entre dos estaciones de una red de metro. El grafo de la red de metro se construyó a partir de la descripción dada y todas las conexiones tienen el mismo costo.

---

## 1. Análisis del Problema
El objetivo es permitir que un pasajero encuentre la ruta más corta entre dos estaciones usando dos estrategias diferentes:
- **Breadth-First Search (BFS)** → Explora el grafo nivel por nivel, ideal para rutas más cortas cuando los costos son uniformes.
- **Iterative Deepening Search (IDS)** → Combina profundidad con incremento progresivo del límite de búsqueda, más eficiente en memoria pero más lento.

**Definición del problema:**
- **Estado inicial:** Estación donde comienza el pasajero.
- **Estado objetivo:** Estación donde desea llegar.
- **Acciones:** Moverse a cualquier estación conectada directamente.
- **Espacio de estados:** Todas las combinaciones posibles de estaciones y movimientos.
- **Modelo de transición:** El estado resultante de moverse a otra estación conectada.

---

## 2. Representación del Grafo
La red de metro tiene 10 estaciones con las siguientes conexiones:

```plaintext
A: B, C
B: A, D, E
C: A, F
D: B, G
E: B, H, I
F: C, J
G: D
H: E
I: E, J
J: F, I
```

**Implementación en Python:**
```python
metro = {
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
```

---

## 3. Algoritmos Implementados

### Breadth-First Search (BFS)
- Utiliza una **cola (queue)** para explorar rutas en orden de profundidad creciente.
- Garantiza encontrar la ruta más corta en términos de número de pasos cuando los costos son iguales.

### Iterative Deepening Search (IDS)
- Realiza búsquedas en profundidad (**DFS**) con un límite que se incrementa en cada iteración.
- Consume menos memoria que BFS pero puede ser más lento porque reexplora nodos.

---

## 4. Ejecución y Resultados

**Código usado para medir tiempo y memoria:**
```python
import time
import tracemalloc

# BFS
start_time = time.time()
tracemalloc.start()
ruta_bfs = bfs(metro, 'A', 'J')
mem_bfs = tracemalloc.get_traced_memory()[1]
time_bfs = time.time() - start_time
tracemalloc.stop()

# IDS
start_time = time.time()
tracemalloc.start()
ruta_ids = ids(metro, 'A', 'J')
mem_ids = tracemalloc.get_traced_memory()[1]
time_ids = time.time() - start_time
tracemalloc.stop()
```

**Resultados obtenidos:**
| Algoritmo | Ruta encontrada | Tiempo (segundos) | Memoria (bytes) |
|-----------|----------------|------------------|----------------|
| BFS       | A → C → F → J  | 0.00035           | 1,480          |
| IDS       | A → C → F → J  | 0.00087           | 1,056          |

---

## 5. Análisis de las Diferencias
- **BFS** fue más rápido en este caso, ya que explora en amplitud y encuentra la ruta en el menor número de pasos sin reexplorar innecesariamente.
- **IDS** usa menos memoria, ya que no mantiene todos los nodos en memoria como BFS, pero repite exploraciones para cada límite de profundidad, lo que lo hace un poco más lento.
- Ambos encontraron la **misma ruta óptima** porque el costo es uniforme.

---

## 6. Conclusiones
- Cuando el grafo es pequeño y el costo de cada paso es igual, **BFS** es la mejor opción por su rapidez.
- En grafos grandes con limitaciones de memoria, **IDS** puede ser más útil aunque sacrifique algo de velocidad.
- Ambos algoritmos cumplen con encontrar la ruta óptima de **A → J** en este problema.

---

## 7. Ejecución del Código
Para ejecutar este proyecto:
```bash
python navegacion.py
```
