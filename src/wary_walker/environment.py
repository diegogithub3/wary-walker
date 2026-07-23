"""
environment.py

Modela el entorno dinámico del escenario: la aparición progresiva
de manzanas en el mapa.

El entorno conoce el total de manzanas del escenario y cuántas ha
generado hasta el momento, pero esa información NUNCA se expone
directamente al agente. El agente NO tiene una lista ni un mapa de
dónde están todas las manzanas activas: solo puede percibir si hay
una manzana en el nodo exacto donde se encuentra parado, en el
instante en que lo pisa (consultando `manzanas_actuales` únicamente
para esa casilla puntual, nunca para explorar el conjunto completo).
Esta separación es intencional: representa un escenario de
información parcial, donde el agente descubre el entorno únicamente
a través de su propio recorrido, casilla por casilla.

Nota sobre la visualización: la animación (`visualization.py`) sí
dibuja todas las manzanas activas a la vez en el mapa, como una
vista completa para quien observa la simulación. Eso es solo un
recurso gráfico para el usuario humano y no representa información
que el agente utilice para decidir su recorrido.

"""

import random
from typing import Set, Tuple

Coordenada = Tuple[int, int]

MAXIMO_MANZANAS_POR_TANDA = 10


class Entorno:
    """
    Administra el mapa y la generación dinámica de manzanas.

    Args:
        posiciones_disponibles: nodos válidos donde pueden aparecer
            manzanas (excluye inicio y salida).
        total_manzanas: cantidad total de manzanas que existirán
            en todo el escenario.
        capacidad_bolsa: capacidad máxima de la bolsa del agente.
        semilla_aleatoria: semilla opcional para resultados reproducibles.
    """

    def __init__(
        self,
        posiciones_disponibles,
        total_manzanas: int,
        capacidad_bolsa: int,
        semilla_aleatoria: int = None,
    ):
        self.posiciones_disponibles = list(posiciones_disponibles)
        self.total_manzanas = total_manzanas
        self.capacidad_bolsa = capacidad_bolsa

        self._aleatorio = random.Random(semilla_aleatoria)

        self.manzanas_generadas = 0
        self.manzanas_actuales: Set[Coordenada] = set()
        self.numero_tanda = 0

    def generar_manzanas(self) -> bool:
        """
        Genera una nueva tanda de hasta MAXIMO_MANZANAS_POR_TANDA
        manzanas.

        Returns:
            True si se generó una nueva tanda.
            False si el entorno ya generó todas las manzanas posibles.
        """

        restantes = self.total_manzanas - self.manzanas_generadas

        if restantes <= 0:
            return False

        cantidad = min(MAXIMO_MANZANAS_POR_TANDA, restantes)

        if cantidad > len(self.posiciones_disponibles):
            raise ValueError(
                "No hay suficientes nodos disponibles "
                "para colocar la tanda de manzanas."
            )

        self.numero_tanda += 1
        self.manzanas_actuales = set(
            self._aleatorio.sample(self.posiciones_disponibles, cantidad)
        )
        self.manzanas_generadas += cantidad

        return True

    def recolectar(self, nodo: Coordenada) -> bool:
        """
        Intenta recolectar la manzana ubicada en `nodo`, si existe.

        Returns:
            True si había una manzana en el nodo y fue removida.
        """

        if nodo in self.manzanas_actuales:
            self.manzanas_actuales.remove(nodo)
            return True

        return False

    def tanda_vacia(self) -> bool:
        """True cuando ya no quedan manzanas visibles en el mapa."""

        return not self.manzanas_actuales

    def reiniciar(self) -> None:
        """Reinicia el estado del entorno para una nueva simulación."""

        self.manzanas_generadas = 0
        self.manzanas_actuales = set()
        self.numero_tanda = 0
