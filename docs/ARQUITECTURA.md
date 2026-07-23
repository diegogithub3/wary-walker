# Arquitectura y decisiones de diseño

## Lógica del algoritmo

El mapa es cargado desde un archivo de texto y transformado en un grafo.
Cada espacio transitable corresponde a un nodo del grafo, mientras que
las murallas (`#`) representan obstáculos que no forman parte del
espacio de búsqueda.

El agente comienza desde el punto **S** y explora el mapa utilizando
**DFS**, desplazándose únicamente entre nodos vecinos. Durante la
exploración pueden aparecer manzanas en posiciones aleatorias del mapa.
Cuando el agente pasa por un nodo que contiene una manzana, ésta es
recolectada automáticamente.

Si la capacidad máxima de la bolsa es alcanzada, el agente finaliza
inmediatamente la exploración y se dirige hacia la salida **E**.

## Separación entorno / agente

El proyecto separa claramente el **entorno** (`environment.py`) del
**agente** (`agent.py`).

El entorno administra el mapa y la aparición dinámica de las manzanas,
mientras que el agente únicamente percibe aquello que observa durante
su recorrido. Esto evita que tome decisiones utilizando información
privilegiada, como la cantidad total de manzanas existentes o cuántas
tandas quedan por generar.

Esta arquitectura representa un escenario de **información parcial**,
donde las decisiones dependen únicamente de la experiencia adquirida
mediante la exploración.

## Selección del algoritmo

Se seleccionó **Depth First Search (DFS)** debido a que el objetivo
principal no es encontrar el camino más corto hacia la salida, sino
recorrer sistemáticamente todo el entorno y construir conocimiento
sobre él.

DFS permite realizar una cobertura completa del mapa, registrar el
recorrido efectuado y posteriormente confirmar dicho conocimiento
mediante nuevas exploraciones.

## Modelo de confianza

El comportamiento del agente se basa en un modelo de confianza
desarrollado para este proyecto. Cada nodo puede encontrarse en uno de
tres estados:

- **0:** nodo no explorado.
- **1:** nodo explorado una vez.
- **2:** nodo confirmado mediante una segunda exploración.

La exploración se divide en dos fases:

- **Cobertura:** todos los nodos pasan de estado **0** a **1**.
- **Confirmación:** el agente vuelve a recorrer el mapa para confirmar
  que no aparecieron nuevos objetos, pasando los nodos de **1** a **2**.

Si durante la fase de confirmación aparece una nueva manzana, el agente
interpreta que el entorno cambió y aplica un **decaimiento global del
conocimiento**, reduciendo la confianza acumulada y reiniciando el
proceso de confirmación.

De esta forma, el agente finaliza la exploración únicamente cuando
existe evidencia suficiente de que el entorno permanece estable.

## Casos considerados durante el diseño

- **La bolsa alcanza su capacidad máxima:** el agente deja
  inmediatamente la exploración y busca la salida.
- **El agente recorre completamente el mapa durante la primera tanda:**
  no asume que ya no existen más manzanas. Realiza una segunda
  exploración para confirmar que no aparecieron nuevos objetos.
- **Durante la confirmación aparecen nuevas manzanas:** el conocimiento
  previamente adquirido pierde validez mediante el mecanismo de
  decaimiento, obligando al agente a reconstruir progresivamente su
  confianza sobre el mapa.
- **Durante la confirmación no aparecen nuevos objetos:** el entorno se
  considera estable y el agente finaliza la exploración dirigiéndose
  hacia la salida.

## Mapa de módulos

| Módulo | Rol |
|---|---|
| `map_loader.py` | Carga y parseo del mapa `.txt` |
| `graph_builder.py` | Construcción del grafo |
| `environment.py` | Generación dinámica de manzanas |
| `agent.py` | Algoritmo DFS y modelo de decisión |
| `visualization.py` | Renderizado y animación |
| `simulation.py` | Orquestación de todo lo anterior |
| `main.py` | CLI de ejecución local |

