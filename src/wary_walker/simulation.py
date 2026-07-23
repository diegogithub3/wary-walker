"""
simulation.py

Orquesta la simulación completa: carga del mapa, construcción del
grafo, creación del entorno dinámico y ejecución del agente DFS.

Este módulo es el punto de integración entre `map_loader`,
`graph_builder`, `environment` y `agent`, y es el que utiliza
`main.py` (CLI) para correr una simulación de punta a punta.
"""

from dataclasses import dataclass
from typing import Dict, Optional

from .agent import AgenteDFS
from .environment import Entorno
from .graph_builder import Grafo, construir_grafo
from .map_loader import Mapa, cargar_mapa


@dataclass
class ConfiguracionSimulacion:
    """Parámetros necesarios para correr una simulación."""

    ruta_mapa: str
    total_manzanas: int
    capacidad_bolsa: int
    semilla_aleatoria: Optional[int] = None


@dataclass
class ResultadoSimulacion:
    """Agrupa todo lo producido por una simulación para su posterior uso."""

    mapa: Mapa
    grafo: Grafo
    entorno: Entorno
    resultado: Dict


def preparar_simulacion(config: ConfiguracionSimulacion):
    """
    Carga el mapa, construye el grafo y crea el entorno dinámico,
    dejando todo listo para ejecutar al agente.

    Returns:
        Tupla (mapa, grafo, entorno).
    """

    mapa = cargar_mapa(config.ruta_mapa)
    grafo = construir_grafo(mapa.estados)

    posiciones_disponibles = list(
        mapa.estados - {mapa.inicio, mapa.salida}
    )

    entorno = Entorno(
        posiciones_disponibles=posiciones_disponibles,
        total_manzanas=config.total_manzanas,
        capacidad_bolsa=config.capacidad_bolsa,
        semilla_aleatoria=config.semilla_aleatoria,
    )

    return mapa, grafo, entorno


def ejecutar_simulacion(config: ConfiguracionSimulacion) -> ResultadoSimulacion:
    """
    Ejecuta una simulación completa de principio a fin.

    Args:
        config: parámetros de la simulación.

    Returns:
        ResultadoSimulacion con el mapa, el grafo, el entorno y el
        resultado final producido por el agente.
    """

    mapa, grafo, entorno = preparar_simulacion(config)

    agente = AgenteDFS(
        grafo=grafo,
        inicio=mapa.inicio,
        salida=mapa.salida,
        entorno=entorno,
    )

    resultado = agente.ejecutar()

    return ResultadoSimulacion(
        mapa=mapa,
        grafo=grafo,
        entorno=entorno,
        resultado=resultado,
    )


def imprimir_resumen(resultado: Dict) -> None:
    """Imprime en consola el resumen final de la simulación."""

    print("\nSIMULACIÓN FINALIZADA\n")
    print(f"Motivo de salida: {resultado['motivo_salida']}")
    print(f"Manzanas totales: {resultado['manzanas_totales']}")
    print(f"Manzanas generadas: {resultado['manzanas_generadas']}")
    print(
        f"Manzanas recolectadas: "
        f"{resultado['manzanas_recolectadas']}/{resultado['capacidad_bolsa']}"
    )
    print(
        f"Manzanas visibles sin recolectar: "
        f"{resultado['manzanas_visibles_restantes']}"
    )
    print(
        f"Manzanas totales no recolectadas: "
        f"{resultado['manzanas_no_recolectadas']}"
    )
    print(f"Bolsa llena: {resultado['bolsa_llena']}")
    print(f"Mapa confirmado: {resultado['mapa_confirmado']}")
    print(f"Vueltas completas: {resultado['vueltas_completas']}")
    print(f"Decaimientos globales: {resultado['decaimientos_globales']}")
    print(
        f"Marcas finales: "
        f"0={resultado['nodos_marca_0']} | "
        f"1={resultado['nodos_marca_1']} | "
        f"2={resultado['nodos_marca_2']}"
    )
    print(f"Pasos realizados: {resultado['pasos']}")
    print(f"Tiempo del algoritmo: {resultado['tiempo']:.6f} segundos")
    print(f"Llegó a E: {resultado['llego_a_salida']}")
    print(f"Posición final: {resultado['posicion_final']}")
