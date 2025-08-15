# Ejercicio 1 - Algoritmo A* Search

##  Análisis del problema
Se busca la ruta más corta desde **Arad** hasta **Bucharest** en el mapa de Rumania, considerando:
- Costos reales entre ciudades.
- Heurística basada en la distancia en línea recta.

##  Aplicación del algoritmo A*
Se implementa **A*** combinando:
- **g(n)**: Costo acumulado desde el inicio.
- **h(n)**: Heurística estimada hasta el objetivo.

Se utiliza una **cola de prioridad** para gestionar la frontera y priorizar los nodos más prometedores.

##  Justificación de porque la ruta encontrada si es optima
La heurística utilizada es **admisible** y **consistente**, lo que garantiza que el algoritmo **A*** encontrará siempre la ruta más corta posible.

##  Integrantes del grupo
- Juan Manuel Florez
