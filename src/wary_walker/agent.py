"""
agent.py

Implementa el agente inteligente que explora el entorno mediante
Depth First Search (DFS) y un modelo de confianza de tres estados:

    0 -> nodo no explorado
    1 -> nodo explorado una vez (fase de cobertura)
    2 -> nodo confirmado mediante una segunda exploración (confirmación)

El agente NO conoce el total de manzanas del escenario, ni cuántas
tandas restan por generarse. Todas sus decisiones se basan
exclusivamente en lo que percibe durante su propio recorrido.
"""

import time
from typing import Dict, List, Optional, Tuple

from .environment import Entorno
from .graph_builder import Grafo

Coordenada = Tuple[int, int]


def buscar_camino_dfs(
    grafo: Grafo, origen: Coordenada, destino: Coordenada
) -> Optional[List[Coordenada]]:
    """
    Busca un camino entre origen y destino utilizando DFS.

    Returns:
        Lista de coordenadas del camino, o None si el destino
        no es alcanzable desde el origen.
    """

    pila = [(origen, [origen])]
    visitados = set()

    while pila:
        nodo_actual, camino = pila.pop()

        if nodo_actual == destino:
            return camino

        if nodo_actual in visitados:
            continue

        visitados.add(nodo_actual)

        for vecino in reversed(grafo[nodo_actual]):
            if vecino not in visitados:
                pila.append((vecino, camino + [vecino]))

    return None


def obtener_nodos_alcanzables(grafo: Grafo, origen: Coordenada) -> set:
    """Obtiene todos los nodos alcanzables desde `origen` dentro del grafo."""

    alcanzables = set()
    pila = [origen]

    while pila:
        nodo = pila.pop()

        if nodo in alcanzables:
            continue

        alcanzables.add(nodo)

        for vecino in grafo[nodo]:
            if vecino not in alcanzables:
                pila.append(vecino)

    return alcanzables


class AgenteDFS:
    """
    Agente explorador basado en DFS con modelo de confianza (0, 1, 2).

    Condiciones para dirigirse hacia la salida (E):
        1. La bolsa alcanza su capacidad máxima.
        2. Todos los nodos alcanzables llegan a marca 2 (mapa confirmado).

    Args:
        grafo: grafo de adyacencia del mapa.
        inicio: posición inicial del agente (S).
        salida: posición de la salida (E).
        entorno: instancia de Entorno que administra las manzanas.
    """

    def __init__(
        self,
        grafo: Grafo,
        inicio: Coordenada,
        salida: Coordenada,
        entorno: Entorno,
    ):
        self.grafo = grafo
        self.inicio = inicio
        self.salida = salida
        self.entorno = entorno

    def ejecutar(self) -> Dict:
        """Ejecuta la simulación completa y retorna el resultado final."""

        entorno = self.entorno
        entorno.reiniciar()

        manzanas_recolectadas = 0
        posicion_actual = self.inicio
        pasos = 0
        historial: List[Dict] = []
        vueltas_completas = 0
        decaimientos_globales = 0

        tiempo_inicio = time.perf_counter()

        nodos_alcanzables = obtener_nodos_alcanzables(self.grafo, self.inicio)
        marcas = {nodo: 0 for nodo in nodos_alcanzables}

        fase_actual = "cobertura"

        def contar_marcas():
            return {
                0: sum(marca == 0 for marca in marcas.values()),
                1: sum(marca == 1 for marca in marcas.values()),
                2: sum(marca == 2 for marca in marcas.values()),
            }

        def todos_visitados_una_vez():
            return all(marca >= 1 for marca in marcas.values())

        def mapa_confirmado():
            return all(marca == 2 for marca in marcas.values())

        def registrar_estado(evento):
            conteo = contar_marcas()
            historial.append(
                {
                    "posicion": posicion_actual,
                    "manzanas_visibles": entorno.manzanas_actuales.copy(),
                    "recolectadas": manzanas_recolectadas,
                    "capacidad": entorno.capacidad_bolsa,
                    "pasos": pasos,
                    "evento": evento,
                    "fase": fase_actual,
                    "marca_0": conteo[0],
                    "marca_1": conteo[1],
                    "marca_2": conteo[2],
                    "vueltas": vueltas_completas,
                    "decaimientos": decaimientos_globales,
                }
            )

        def aplicar_decaimiento_global():
            """
            Se aplica al encontrar una manzana durante la fase de
            confirmación. Transiciones: 2 -> 1, 1 -> 0.
            Después del decaimiento, el agente vuelve a cobertura.
            """

            nonlocal fase_actual, decaimientos_globales

            for nodo in marcas:
                if marcas[nodo] == 2:
                    marcas[nodo] = 1
                elif marcas[nodo] == 1:
                    marcas[nodo] = 0

            decaimientos_globales += 1
            fase_actual = "cobertura"

        def intentar_generar_siguiente_tanda():
            """
            El entorno intenta generar otra tanda. El resultado no se
            utiliza para decidir si el agente debe continuar
            explorando o dirigirse a la salida.
            """

            if entorno.generar_manzanas():
                registrar_estado("nueva tanda")

        def procesar_nodo(nodo, actualizar_marca):
            """
            Procesa la llegada física del agente a un nodo.

            actualizar_marca es True solo la primera vez que ese nodo
            es descubierto dentro de la vuelta DFS actual.
            """

            nonlocal fase_actual, manzanas_recolectadas

            encontro_manzana = False

            if (
                nodo in entorno.manzanas_actuales
                and manzanas_recolectadas < entorno.capacidad_bolsa
            ):
                entorno.recolectar(nodo)
                manzanas_recolectadas += 1
                encontro_manzana = True

                # Si estaba en confirmación, la sorpresa invalida
                # globalmente el conocimiento acumulado.
                if fase_actual == "confirmacion":
                    aplicar_decaimiento_global()
                    registrar_estado("decaimiento global")

                # El entorno genera otra tanda cuando la actual queda
                # vacía. El agente no recibe información sobre si
                # fue o no la última tanda.
                if entorno.tanda_vacia():
                    intentar_generar_siguiente_tanda()

            if actualizar_marca:
                if fase_actual == "cobertura":
                    # Durante cobertura solo se permite 0 -> 1.
                    if marcas[nodo] == 0:
                        marcas[nodo] = 1
                elif fase_actual == "confirmacion":
                    # La confirmación comienza solo cuando todos los
                    # nodos ya alcanzaron al menos marca 1.
                    if marcas[nodo] == 1:
                        marcas[nodo] = 2

            return "manzana recolectada" if encontro_manzana else "movimiento"

        def mover_agente(nueva_posicion, actualizar_marca=False):
            nonlocal posicion_actual, pasos

            posicion_actual = nueva_posicion
            pasos += 1

            evento = procesar_nodo(nueva_posicion, actualizar_marca)
            registrar_estado(evento)

        def realizar_vuelta_dfs():
            """
            Recorre completamente el componente alcanzable mediante DFS.

            Las marcas se actualizan una sola vez por nodo en cada
            vuelta. Los retrocesos se muestran en la animación pero no
            vuelven a aumentar la marca.
            """

            nonlocal vueltas_completas, posicion_actual

            visitados_vuelta = {posicion_actual}
            pila = [[posicion_actual, 0]]  # [nodo, índice próximo vecino]

            evento_inicial = procesar_nodo(posicion_actual, actualizar_marca=True)
            registrar_estado(evento_inicial)

            while pila:

                if manzanas_recolectadas >= entorno.capacidad_bolsa:
                    return "bolsa_llena"

                if mapa_confirmado():
                    return "mapa_confirmado"

                nodo_actual, indice_vecino = pila[-1]
                vecinos = self.grafo[nodo_actual]

                if indice_vecino < len(vecinos):
                    vecino = vecinos[indice_vecino]
                    pila[-1][1] += 1

                    if vecino not in visitados_vuelta:
                        visitados_vuelta.add(vecino)
                        mover_agente(vecino, actualizar_marca=True)
                        pila.append([vecino, 0])
                else:
                    pila.pop()

                    if pila:
                        nodo_anterior = pila[-1][0]
                        mover_agente(nodo_anterior, actualizar_marca=False)

            vueltas_completas += 1
            return "vuelta_completa"

        # ESTADO INICIAL Y PRIMERA TANDA

        registrar_estado("inicio")
        intentar_generar_siguiente_tanda()

        # FASE DE EXPLORACIÓN AUTÓNOMA

        motivo_salida = None

        while True:
            if manzanas_recolectadas >= entorno.capacidad_bolsa:
                registrar_estado("bolsa llena")
                motivo_salida = "bolsa llena"
                break

            if mapa_confirmado():
                registrar_estado("mapa confirmado")
                motivo_salida = "mapa confirmado"
                break

            resultado_vuelta = realizar_vuelta_dfs()

            if resultado_vuelta == "bolsa_llena":
                registrar_estado("bolsa llena")
                motivo_salida = "bolsa llena"
                break

            if resultado_vuelta == "mapa_confirmado":
                registrar_estado("mapa confirmado")
                motivo_salida = "mapa confirmado"
                break

            if fase_actual == "cobertura" and todos_visitados_una_vez():
                fase_actual = "confirmacion"
                registrar_estado("primera cobertura completa")
                registrar_estado("inicio de confirmación")

        # BUSCAR LA SALIDA E

        registrar_estado("buscando salida")

        camino_salida = buscar_camino_dfs(self.grafo, posicion_actual, self.salida)
        llego_a_salida = camino_salida is not None

        if camino_salida is not None:
            for nodo in camino_salida[1:]:
                mover_agente(nodo, actualizar_marca=False)
            registrar_estado("salida alcanzada")
        else:
            registrar_estado("salida inaccesible")

        tiempo_total = time.perf_counter() - tiempo_inicio
        conteo_final = contar_marcas()

        return {
            "historial": historial,
            "camino_recorrido": [estado["posicion"] for estado in historial],
            "pasos": pasos,
            "tiempo": tiempo_total,
            "manzanas_totales": entorno.total_manzanas,
            "manzanas_generadas": entorno.manzanas_generadas,
            "manzanas_recolectadas": manzanas_recolectadas,
            "manzanas_visibles_restantes": len(entorno.manzanas_actuales),
            "manzanas_no_recolectadas": (
                entorno.total_manzanas - manzanas_recolectadas
            ),
            "capacidad_bolsa": entorno.capacidad_bolsa,
            "bolsa_llena": manzanas_recolectadas >= entorno.capacidad_bolsa,
            "mapa_confirmado": mapa_confirmado(),
            "motivo_salida": motivo_salida,
            "vueltas_completas": vueltas_completas,
            "decaimientos_globales": decaimientos_globales,
            "marcas_finales": marcas.copy(),
            "nodos_marca_0": conteo_final[0],
            "nodos_marca_1": conteo_final[1],
            "nodos_marca_2": conteo_final[2],
            "llego_a_salida": llego_a_salida,
            "posicion_final": posicion_actual,
        }
