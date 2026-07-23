"""
visualization.py

Renderiza y anima la simulación utilizando Matplotlib, de forma que
funcione en cualquier IDE: VS Code, PyCharm, terminal, etc.

Ofrece dos modos de uso:
    - Ventana interactiva en vivo (`animar_en_vivo`).
    - Exportación a un archivo .gif (`exportar_animacion_gif`).

Ambos modos reutilizan la misma lógica de reconstrucción de
recorridos (cobertura, confirmación y camino final hacia la salida)
a partir del historial generado por el agente.

"""

from typing import Dict, List, Tuple

import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation, PillowWriter
from matplotlib.patches import Rectangle

from .map_loader import Mapa

Coordenada = Tuple[int, int]

# Duración (en segundos) asociada a cada tipo de evento durante
# la reproducción en vivo.
DURACIONES_EVENTOS = {
    "movimiento": 0.05,
    "manzana recolectada": 0.6,
    "nueva tanda": 1.0,
    "primera cobertura completa": 1.0,
    "inicio de confirmación": 1.0,
    "decaimiento global": 1.5,
    "mapa confirmado": 1.5,
    "bolsa llena": 1.0,
    "buscando salida": 1.0,
    "salida alcanzada": 1.5,
    "salida inaccesible": 1.5,
    "inicio": 0.5,
}

DURACION_PREDETERMINADA = 0.3


def _coordenadas_recorrido(recorrido: List[Coordenada]):
    """Convierte nodos (fila, columna) a coordenadas de Matplotlib."""

    columnas = [columna for fila, columna in recorrido]
    filas = [-fila for fila, columna in recorrido]
    return columnas, filas


def construir_frames(historial: List[Dict]) -> List[Dict]:
    """
    Precalcula, para cada estado del historial, los recorridos
    acumulados de cobertura, confirmación y salida hasta ese punto.

    Esto permite que tanto la animación en vivo como la exportación
    a GIF utilicen exactamente la misma lógica de reconstrucción.
    """

    frames = []

    recorrido_cobertura: List[Coordenada] = []
    recorrido_confirmacion: List[Coordenada] = []
    recorrido_salida: List[Coordenada] = []
    buscando_salida = False

    for estado in historial:
        posicion = estado["posicion"]
        evento = estado["evento"]
        fase = estado["fase"]

        if evento == "buscando salida":
            buscando_salida = True
            recorrido_salida = [posicion]

        elif evento == "decaimiento global":
            if not recorrido_confirmacion or recorrido_confirmacion[-1] != posicion:
                recorrido_confirmacion.append(posicion)

            recorrido_cobertura = recorrido_confirmacion.copy()
            recorrido_confirmacion = []

        elif buscando_salida:
            recorrido_salida.append(posicion)

        elif fase == "confirmacion":
            recorrido_confirmacion.append(posicion)

        elif fase == "cobertura":
            recorrido_cobertura.append(posicion)

        frames.append(
            {
                "estado": estado,
                "recorrido_cobertura": list(recorrido_cobertura),
                "recorrido_confirmacion": list(recorrido_confirmacion),
                "recorrido_salida": list(recorrido_salida),
            }
        )

    return frames


def _dibujar_frame(ax, mapa: Mapa, frame: Dict) -> None:
    """Dibuja un único cuadro (frame) de la simulación sobre `ax`."""

    ax.clear()

    estado = frame["estado"]
    posicion = estado["posicion"]
    manzanas = estado["manzanas_visibles"]

    # Murallas
    for fila, contenido in enumerate(mapa.lineas):
        for columna, simbolo in enumerate(contenido):
            if simbolo == "#":
                ax.add_patch(
                    Rectangle(
                        (columna - 0.5, -fila - 0.5),
                        1,
                        1,
                        facecolor="black",
                        edgecolor="black",
                    )
                )

    # Cobertura 0 -> 1
    if len(frame["recorrido_cobertura"]) > 1:
        columnas, filas = _coordenadas_recorrido(frame["recorrido_cobertura"])
        ax.plot(
            columnas, filas, linewidth=2.5, alpha=0.45,
            color="gray", label="Cobertura 0 -> 1",
        )

    # Confirmación 1 -> 2
    if len(frame["recorrido_confirmacion"]) > 1:
        columnas, filas = _coordenadas_recorrido(frame["recorrido_confirmacion"])
        ax.plot(
            columnas, filas, linewidth=3, alpha=0.9,
            color="red", label="Confirmación 1 -> 2",
        )

    # Camino final hacia E
    if len(frame["recorrido_salida"]) > 1:
        columnas, filas = _coordenadas_recorrido(frame["recorrido_salida"])
        ax.plot(
            columnas, filas, linewidth=3, alpha=1.0,
            color="royalblue", label="Camino hacia E",
        )

    # Manzanas
    for fila, columna in manzanas:
        ax.scatter(columna, -fila, marker="o", s=120, color="red", zorder=5)

    # Inicio
    fila_s, columna_s = mapa.inicio
    ax.scatter(
        columna_s, -fila_s, marker="D", s=160, color="green",
        edgecolors="black", linewidths=0.7, label="Inicio S", zorder=6,
    )

    # Salida
    fila_e, columna_e = mapa.salida
    ax.scatter(
        columna_e, -fila_e, marker="X", s=170, color="red",
        edgecolors="black", linewidths=0.7, label="Salida E", zorder=6,
    )

    # Agente
    fila_agente, columna_agente = posicion
    ax.scatter(
        columna_agente, -fila_agente, marker="*", s=300, color="gold",
        edgecolors="black", linewidths=0.8, label="Agente", zorder=7,
    )

    ax.set_title(
        f"Evento: {estado['evento']}\n"
        f"Fase: {estado['fase']} | "
        f"Bolsa: {estado['recolectadas']}/{estado['capacidad']} | "
        f"Pasos: {estado['pasos']}\n"
        f"Marcas: 0={estado['marca_0']} | "
        f"1={estado['marca_1']} | "
        f"2={estado['marca_2']} | "
        f"Manzanas en mapa: {len(manzanas)}"
    )

    ax.set_xlim(-0.5, mapa.cantidad_columnas - 0.5)
    ax.set_ylim(-mapa.cantidad_filas + 0.5, 0.5)
    ax.set_aspect("equal")
    ax.axis("off")
    ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.02), ncol=2)


def animar_en_vivo(mapa: Mapa, historial: List[Dict]) -> None:
    """
    Muestra la simulación en una ventana interactiva de Matplotlib.

    Recomendado para ejecución local en VS Code, PyCharm o terminal
    con soporte gráfico.
    """

    frames = construir_frames(historial)

    fig, ax = plt.subplots(figsize=(10, 7))
    plt.tight_layout()

    def actualizar(indice):
        frame = frames[indice]
        _dibujar_frame(ax, mapa, frame)
        plt.tight_layout()

    duraciones = [
        DURACIONES_EVENTOS.get(frame["estado"]["evento"], DURACION_PREDETERMINADA)
        for frame in frames
    ]
    intervalo_ms = int((sum(duraciones) / len(duraciones)) * 1000)

    animacion = FuncAnimation(
        fig,
        actualizar,
        frames=len(frames),
        interval=max(intervalo_ms, 30),
        repeat=False,
    )

    plt.show()
    return animacion


def exportar_animacion_gif(
    mapa: Mapa, historial: List[Dict], ruta_salida: str, fps: int = 5
) -> str:
    """
    Exporta la simulación completa como un archivo .gif.

    Útil para incluir la animación en el README de GitHub o
    compartirla sin necesidad de ejecutar el proyecto.

    Args:
        mapa: mapa cargado de la simulación.
        historial: historial de estados producido por el agente.
        ruta_salida: ruta del archivo .gif a generar.
        fps: cuadros por segundo del gif exportado.

    Returns:
        La ruta del archivo generado.
    """

    frames = construir_frames(historial)

    fig, ax = plt.subplots(figsize=(10, 7))
    plt.tight_layout()

    def actualizar(indice):
        frame = frames[indice]
        _dibujar_frame(ax, mapa, frame)
        plt.tight_layout()

    animacion = FuncAnimation(fig, actualizar, frames=len(frames), repeat=False)

    animacion.save(ruta_salida, writer=PillowWriter(fps=fps))
    plt.close(fig)

    return ruta_salida
