"""
graph_builder.py

Construye el grafo de adyacencia a partir del conjunto de nodos
transitables (estados) obtenido por `map_loader`.

Cada nodo se conecta únicamente con sus vecinos ortogonales
(arriba, abajo, izquierda, derecha) que también sean transitables.
"""

from typing import Dict, List, Set, Tuple

Coordenada = Tuple[int, int]
Grafo = Dict[Coordenada, List[Coordenada]]

# Movimientos permitidos dentro del mapa
MOVIMIENTOS = [
    (-1, 0),  # arriba
    (1, 0),   # abajo
    (0, -1),  # izquierda
    (0, 1),   # derecha
]


def construir_grafo(estados: Set[Coordenada]) -> Grafo:
    """
    Crea las conexiones entre nodos vecinos.

    Args:
        estados: conjunto de coordenadas transitables del mapa.

    Returns:
        Diccionario {nodo: [vecinos]} que representa el grafo.
    """

    grafo: Grafo = {}

    for nodo in estados:
        fila, columna = nodo
        vecinos = []

        for movimiento_fila, movimiento_columna in MOVIMIENTOS:
            vecino = (fila + movimiento_fila, columna + movimiento_columna)

            if vecino in estados:
                vecinos.append(vecino)

        grafo[nodo] = vecinos

    return grafo


def resumen_grafo(grafo: Grafo, cantidad_ejemplos: int = 10) -> str:
    """Genera un resumen textual del grafo construido, útil para consola."""

    conexiones = sum(len(vecinos) for vecinos in grafo.values())

    ejemplos = "\n".join(
        f"{nodo} -> {vecinos}"
        for nodo, vecinos in list(grafo.items())[:cantidad_ejemplos]
    )

    return (
        f"Grafo creado correctamente\n\n"
        f"Cantidad de nodos: {len(grafo)}\n"
        f"Cantidad de conexiones: {conexiones}\n\n"
        f"Ejemplo de nodos conectados:\n\n{ejemplos}"
    )
