"""Pruebas básicas para graph_builder y agent."""

import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from src.wary_walker.agent import AgenteDFS, buscar_camino_dfs  # noqa: E402
from src.wary_walker.environment import Entorno  # noqa: E402
from src.wary_walker.graph_builder import construir_grafo  # noqa: E402
from src.wary_walker.map_loader import parsear_mapa  # noqa: E402

MAPA_SIMPLE = [
    "#####",
    "#S  #",
    "# # #",
    "#  E#",
    "#####",
]


def _preparar():
    mapa = parsear_mapa(MAPA_SIMPLE)
    grafo = construir_grafo(mapa.estados)
    return mapa, grafo


def test_construir_grafo_conecta_vecinos():
    mapa, grafo = _preparar()

    assert mapa.inicio in grafo
    assert len(grafo[mapa.inicio]) > 0


def test_buscar_camino_dfs_encuentra_ruta():
    mapa, grafo = _preparar()

    camino = buscar_camino_dfs(grafo, mapa.inicio, mapa.salida)

    assert camino is not None
    assert camino[0] == mapa.inicio
    assert camino[-1] == mapa.salida


def test_agente_finaliza_y_llega_a_la_salida_sin_manzanas():
    mapa, grafo = _preparar()

    posiciones_disponibles = list(mapa.estados - {mapa.inicio, mapa.salida})

    entorno = Entorno(
        posiciones_disponibles=posiciones_disponibles,
        total_manzanas=0,
        capacidad_bolsa=5,
        semilla_aleatoria=42,
    )

    agente = AgenteDFS(
        grafo=grafo, inicio=mapa.inicio, salida=mapa.salida, entorno=entorno
    )

    resultado = agente.ejecutar()

    assert resultado["llego_a_salida"] is True
    assert resultado["posicion_final"] == mapa.salida
    assert resultado["mapa_confirmado"] is True


def test_agente_se_detiene_al_llenar_la_bolsa():
    mapa, grafo = _preparar()

    posiciones_disponibles = list(mapa.estados - {mapa.inicio, mapa.salida})

    entorno = Entorno(
        posiciones_disponibles=posiciones_disponibles,
        total_manzanas=len(posiciones_disponibles),
        capacidad_bolsa=1,
        semilla_aleatoria=1,
    )

    agente = AgenteDFS(
        grafo=grafo, inicio=mapa.inicio, salida=mapa.salida, entorno=entorno
    )

    resultado = agente.ejecutar()

    assert resultado["manzanas_recolectadas"] == 1
    assert resultado["motivo_salida"] == "bolsa llena"
