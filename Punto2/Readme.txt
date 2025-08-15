## Ejercicio 2 – Maze Problem

###  Análisis del Problema
El problema consiste en encontrar un camino óptimo en un laberinto desde una posición inicial hasta una meta, evitando paredes y considerando diferentes costos de movimiento.  
El algoritmo **A\*** se utiliza porque combina costo real `g(n)` y heurística `h(n)`, lo que permite encontrar soluciones óptimas de forma eficiente.

---

###  Cambios realizados
- **Laberinto original**: Resuelto usando A\* con costo uniforme (cada paso cuesta 1).  
- **Cambio en la función de costo**: Se introdujo un nuevo tipo de celda (`2`) que representa terreno difícil, con un costo de `5` por entrar en ella. Esto obliga al algoritmo a buscar rutas que minimicen el paso por estas celdas.  
- **Múltiples salidas**: Se adaptó el algoritmo para aceptar una lista de metas y elegir la que produzca el menor costo total.  
- **Laberinto grande con obstáculos adicionales**: Se probó un laberinto de `10x10` con paredes y terreno difícil para analizar el rendimiento.

---

###  Resultados
- **Costo uniforme**: El algoritmo elige la ruta más corta en número de pasos.  
- **Costo con terreno difícil**: Evita las celdas con mayor costo, incluso si eso implica dar un rodeo.  
- **Múltiples salidas**: Se prueba cada meta posible y se elige la más económica.  
- **Laberinto grande**: Funciona, pero el tiempo de ejecución y uso de memoria aumentan, lo que es una limitación para laberintos muy grandes.

---

###  Respuestas a las preguntas

**¿Cómo cambia el comportamiento si cambiamos la función de costo?**  
El algoritmo prioriza rutas con menor costo acumulado, aunque sean más largas en distancia. Esto cambia el camino elegido cuando hay obstáculos costosos.

**¿Qué sucede si hay múltiples salidas? ¿Cómo modificarlo?**  
El algoritmo original busca un único objetivo. Para múltiples salidas, se repite la búsqueda para cada meta y se selecciona la que tenga menor costo.

**Modificación con laberinto más grande y otros obstáculos:**  
- Se añadieron celdas de terreno difícil y paredes adicionales.  
- **Limitación**: A\* requiere más memoria y tiempo en espacios grandes, ya que debe almacenar muchos nodos en memoria.
