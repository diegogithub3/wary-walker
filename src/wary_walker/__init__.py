"""
wary_walker
============

Paquete que implementa un agente inteligente capaz de explorar un
entorno representado como un grafo utilizando el algoritmo
Depth First Search (DFS), con un modelo de confianza de tres estados
(0, 1, 2) para manejar entornos dinámicos con objetos que aparecen
progresivamente.

Módulos:
    map_loader       -> Carga y parseo de mapas en formato .txt
    graph_builder    -> Construcción del grafo a partir del mapa
    environment      -> Entorno dinámico (generación de manzanas)
    agent            -> Agente DFS con modelo de confianza (0, 1, 2)
    simulation       -> Orquestación de la simulación completa
    visualization    -> Renderizado y animación con Matplotlib
"""

__version__ = "1.0.0"
