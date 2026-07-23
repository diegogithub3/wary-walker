"""
main.py

Punto de entrada del proyecto para ejecución local (VS Code, PyCharm,
terminal, etc.). Reemplaza la carga de archivos y los widgets
interactivos de Google Colab por argumentos de línea de comandos
y/o entrada estándar (input).

Ejemplos de uso:

    # Ejecutar con valores por argumentos, mostrando la animación
    python main.py --mapa maps/mapa_ejemplo.txt --manzanas 15 --bolsa 5

    # Ejecutar y exportar la animación como GIF (sin ventana emergente)
    python main.py --mapa maps/mapa_ejemplo.txt --manzanas 15 --bolsa 5 \\
        --exportar-gif assets/simulacion.gif --sin-ventana

    # Ejecutar sin argumentos (se solicitarán por consola)
    python main.py
    
"""

import argparse
import sys

from src.wary_walker.graph_builder import resumen_grafo
from src.wary_walker.map_loader import resumen_mapa
from src.wary_walker.simulation import (
    ConfiguracionSimulacion,
    ejecutar_simulacion,
    imprimir_resumen,
    preparar_simulacion,
)
from src.wary_walker.visualization import animar_en_vivo, exportar_animacion_gif


def analizar_argumentos() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description=(
            "Explorador Inteligente de Entornos Dinámicos mediante DFS"
        )
    )

    parser.add_argument(
        "--mapa",
        type=str,
        default=None,
        help="Ruta al archivo .txt con el mapa (por defecto se pregunta "
        "por consola).",
    )
    parser.add_argument(
        "--manzanas",
        type=int,
        default=None,
        help="Cantidad total de manzanas del escenario.",
    )
    parser.add_argument(
        "--bolsa",
        type=int,
        default=None,
        help="Capacidad máxima de la bolsa del agente.",
    )
    parser.add_argument(
        "--semilla",
        type=int,
        default=None,
        help="Semilla aleatoria opcional, para resultados reproducibles.",
    )
    parser.add_argument(
        "--exportar-gif",
        type=str,
        default=None,
        metavar="RUTA",
        help="Si se indica, exporta la animación completa a un .gif en "
        "esa ruta, en lugar de (o además de) mostrarla en una ventana.",
    )
    parser.add_argument(
        "--sin-ventana",
        action="store_true",
        help="No abre la ventana interactiva de Matplotlib. Útil junto "
        "con --exportar-gif en entornos sin pantalla (servidores, CI).",
    )

    return parser.parse_args()


def pedir_si_falta(valor, mensaje, tipo=str):
    if valor is not None:
        return valor
    return tipo(input(mensaje))


def main() -> int:
    argumentos = analizar_argumentos()

    ruta_mapa = pedir_si_falta(
        argumentos.mapa, "Ruta del archivo del mapa (.txt): "
    )
    total_manzanas = pedir_si_falta(
        argumentos.manzanas, "Cantidad total de manzanas del escenario: ", int
    )
    capacidad_bolsa = pedir_si_falta(
        argumentos.bolsa, "Capacidad máxima de la bolsa: ", int
    )

    config = ConfiguracionSimulacion(
        ruta_mapa=ruta_mapa,
        total_manzanas=total_manzanas,
        capacidad_bolsa=capacidad_bolsa,
        semilla_aleatoria=argumentos.semilla,
    )

    try:
        mapa, grafo, _ = preparar_simulacion(config)
    except (FileNotFoundError, ValueError) as error:
        print(f"\nError al preparar la simulación: {error}")
        return 1

    print(resumen_mapa(mapa))
    print()
    print(resumen_grafo(grafo))
    print()
    print("Ejecutando DFS...")

    resultado_simulacion = ejecutar_simulacion(config)
    resultado = resultado_simulacion.resultado

    if argumentos.exportar_gif:
        print(f"\nExportando animación a: {argumentos.exportar_gif}")
        exportar_animacion_gif(
            resultado_simulacion.mapa,
            resultado["historial"],
            argumentos.exportar_gif,
        )
        print("Animación exportada correctamente.")

    if not argumentos.sin_ventana:
        animar_en_vivo(resultado_simulacion.mapa, resultado["historial"])

    imprimir_resumen(resultado)

    return 0


if __name__ == "__main__":
    sys.exit(main())
