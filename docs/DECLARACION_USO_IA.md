# Declaración de Uso de Inteligencia Artificial

**Proyecto:** Desarrollo de un agente explorador basado en DFS para la
recolección de objetos en un entorno dinámico representado mediante grafos.

## Objetivo del uso de IA

Durante el desarrollo del proyecto se utilizó ChatGPT como herramienta de
apoyo para la implementación del software. La IA fue utilizada como
asistente para la generación de código, depuración, organización modular
del programa y apoyo en la implementación de la interfaz gráfica, siempre
bajo supervisión y revisión del autor.

## Aportes del autor

Las decisiones técnicas, conceptuales y el diseño del proyecto fueron
desarrollados por el autor. Entre los principales aportes destacan:

- Definición del modelo del entorno basado en un mapa transformado en
  un grafo.
- Selección del algoritmo DFS como estrategia principal de exploración.
- Diseño del comportamiento del agente y de su proceso de toma de
  decisiones.
- Separación entre el conocimiento del entorno y el conocimiento
  disponible para el agente.
- Diseño del mecanismo de confirmación del mapa mediante marcas de
  exploración (0, 1 y 2).
- Diseño del mecanismo de decaimiento global del conocimiento cuando
  aparecen nuevos objetos durante la fase de confirmación.
- Definición de la lógica de finalización basada en evidencia obtenida
  mediante exploración.
- Diseño de la representación gráfica utilizada para visualizar las
  distintas fases de exploración.

## Correcciones y guía proporcionadas a la IA

Durante el desarrollo, las propuestas generadas por la IA fueron
evaluadas críticamente y modificadas cuando no se ajustaban al
comportamiento esperado del agente. Entre las principales intervenciones
del autor se encuentran:

- Simplificación de la estructura inicial del programa para eliminar
  componentes innecesarios.
- Corrección de propuestas que entregaban información privilegiada al
  agente, manteniendo un modelo de percepción limitado.
- Rediseño del criterio de finalización del algoritmo, sustituyendo la
  dependencia de información global por un mecanismo basado únicamente
  en la exploración del entorno.
- Ajustes iterativos en la representación gráfica para reflejar
  correctamente los estados internos del algoritmo y facilitar su
  interpretación durante la ejecución.

## Aporte de la Inteligencia Artificial

La IA contribuyó como herramienta de apoyo en la implementación técnica
de la solución, colaborando en la generación y organización del código,
detección de errores, optimización de funciones y asistencia en
implementación funcional en Python.

