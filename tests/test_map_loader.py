"""Pruebas básicas para el módulo map_loader."""

import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from src.wary_walker.map_loader import parsear_mapa  # noqa: E402


def test_parsear_mapa_detecta_inicio_y_salida():
    lineas = [
        "###",
        "#S#",
        "# #",
        "#E#",
        "###",
    ]

    mapa = parsear_mapa(lineas)

    assert mapa.inicio == (1, 1)
    assert mapa.salida == (3, 1)
    assert (2, 1) in mapa.estados
    assert (0, 0) not in mapa.estados


def test_parsear_mapa_sin_inicio_lanza_error():
    lineas = [
        "###",
        "# #",
        "#E#",
        "###",
    ]

    try:
        parsear_mapa(lineas)
        assert False, "Se esperaba un ValueError por falta de 'S'"
    except ValueError:
        pass
