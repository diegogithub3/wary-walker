"""
map_loader.py

Responsable de cargar un mapa desde un archivo .txt y transformarlo
en la representación básica que utiliza el resto del proyecto:
    - conjunto de nodos transitables (estados)
    - posición de inicio (S)
    - posición de salida (E)
    - dimensiones del mapa

Formato del mapa:
    '#'                  -> muralla
    ' ' (espacio)        -> nodo transitable
    'S'                  -> punto de inicio
    'E'                  -> punto de salida

Todos los mapas deben mantener una estructura de angulos rectos.
"""

from dataclasses import dataclass
from typing import List, Set, Tuple


Coordenada = Tuple[int, int]


@dataclass
class Mapa:
    """Representa el mapa cargado y su información básica."""

    lineas: List[str]
    estados: Set[Coordenada]
    inicio: Coordenada
    salida: Coordenada
    cantidad_filas: int
    cantidad_columnas: int

    def __str__(self) -> str:  # pragma: no cover - solo utilidad visual
        return "\n".join(self.lineas)


def cargar_mapa_desde_archivo(ruta_archivo: str) -> List[str]:
    """
    Lee un archivo .txt respetando espacios y saltos de línea.

    Args:
        ruta_archivo: ruta al archivo de texto con el mapa.

    Returns:
        Lista de strings, una por cada fila del mapa.
    """

    with open(ruta_archivo, "r", encoding="utf-8") as archivo:
        return archivo.read().splitlines()


def parsear_mapa(lineas: List[str]) -> Mapa:
    """
    Convierte las líneas del mapa en la representación estructurada
    (Mapa) utilizada por el resto de los módulos.

    Args:
        lineas: líneas de texto que representan el mapa.

    Raises:
        ValueError: si el mapa no contiene un punto de inicio (S)
            o un punto de salida (E).

    Returns:
        Instancia de Mapa con estados, inicio, salida y dimensiones.
    """

    estados: Set[Coordenada] = set()
    inicio = None
    salida = None

    for fila, contenido in enumerate(lineas):
        for columna, simbolo in enumerate(contenido):

            # Los espacios, S y E son nodos transitables
            if simbolo in (" ", "S", "E"):
                estados.add((fila, columna))

            if simbolo == "S":
                inicio = (fila, columna)
            elif simbolo == "E":
                salida = (fila, columna)

    if inicio is None:
        raise ValueError("El mapa no contiene un punto de inicio 'S'.")

    if salida is None:
        raise ValueError("El mapa no contiene un punto de salida 'E'.")

    cantidad_filas = len(lineas)
    cantidad_columnas = max(len(fila) for fila in lineas)

    return Mapa(
        lineas=lineas,
        estados=estados,
        inicio=inicio,
        salida=salida,
        cantidad_filas=cantidad_filas,
        cantidad_columnas=cantidad_columnas,
    )


def cargar_mapa(ruta_archivo: str) -> Mapa:
    """Atajo que combina la carga y el parseo del mapa en un solo paso."""

    lineas = cargar_mapa_desde_archivo(ruta_archivo)
    return parsear_mapa(lineas)


def resumen_mapa(mapa: Mapa) -> str:
    """Genera un resumen textual del mapa cargado, útil para consola."""

    return (
        f"Mapa cargado correctamente:\n\n"
        f"{mapa}\n\n"
        f"Dimensiones: {mapa.cantidad_filas} x {mapa.cantidad_columnas}\n"
        f"Cantidad de nodos: {len(mapa.estados)}\n"
        f"Inicio: {mapa.inicio}\n"
        f"Salida: {mapa.salida}"
    )
