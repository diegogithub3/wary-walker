# WaryWalker — Explorador Inteligente de Entornos Dinámicos mediante DFS

Agente inteligente que explora un entorno representado como un grafo
utilizando **Depth First Search (DFS)**, recolecta objetos que aparecen
dinámicamente y, una vez confirmado que el entorno es estable (o al
llenar su capacidad), se dirige a la salida.

> Este proyecto fue originalmente desarrollado como notebook de
> **Google Colab** y fue reestructurado en un proyecto Python modular
> para poder ejecutarse en cualquier IDE (VS Code, PyCharm, terminal)
> y versionarse correctamente en GitHub. Ver
> [`docs/ARQUITECTURA.md`](docs/ARQUITECTURA.md) para el detalle de la
> lógica del algoritmo y las decisiones de diseño.

## Tabla de contenidos

- [Estructura del proyecto](#estructura-del-proyecto)
- [Requisitos](#requisitos)
- [Instalación](#instalación)
- [Ejecución](#ejecución)
- [Formato del mapa](#formato-del-mapa)
- [Pruebas](#pruebas)
- [Subir el proyecto a GitHub](#subir-el-proyecto-a-github)
- [Documentación adicional](#documentación-adicional)
- [Autor](#autor)

## Estructura del proyecto

```
wary-walker/
├── main.py                        # Punto de entrada (CLI)
├── requirements.txt                # Dependencias del proyecto
├── .gitignore
├── LICENSE
├── README.md
├── maps/
│   └── mapa_ejemplo.txt            # Mapa de ejemplo
├── assets/                         # Gifs/animaciones exportadas (ignorado por git)
├── docs/
│   ├── ARQUITECTURA.md             # Lógica del algoritmo y diseño
│   └── DECLARACION_USO_IA.md       # Declaración de uso de IA
├── src/
│   └── wary_walker/
│       ├── __init__.py
│       ├── map_loader.py           # Carga y parseo del mapa .txt
│       ├── graph_builder.py        # Construcción del grafo
│       ├── environment.py          # Entorno dinámico (manzanas)
│       ├── agent.py                # Agente DFS + modelo de confianza
│       ├── simulation.py           # Orquestación de la simulación
│       └── visualization.py        # Renderizado y animación (Matplotlib)
└── tests/
    ├── test_map_loader.py
    └── test_graph_and_agent.py
```

## Requisitos

- Python 3.9 o superior
- pip

## Instalación

```bash
# 1. Clonar el repositorio
git clone https://github.com/<tu-usuario>/wary-walker.git
cd wary-walker

# 2. Crear un entorno virtual (recomendado)
python -m venv .venv
source .venv/bin/activate      # En Windows: .venv\Scripts\activate

# 3. Instalar dependencias
pip install -r requirements.txt
```

## Ejecución

### Opción 1: con argumentos (recomendado)

```bash
python main.py --mapa maps/mapa_ejemplo.txt --manzanas 15 --bolsa 5
```

Esto abrirá una ventana de Matplotlib con la animación completa de la
exploración y, al finalizar, imprimirá en consola el resumen
estadístico de la simulación.

### Opción 2: sin argumentos

```bash
python main.py
```

El programa solicitará por consola la ruta del mapa, la cantidad total
de manzanas y la capacidad de la bolsa.

### Opción 3: exportar la animación como GIF

Útil para incluirla en el README, compartirla, o ejecutar en un
entorno sin pantalla (por ejemplo, un servidor o un pipeline de CI):

```bash
python main.py \
  --mapa maps/mapa_ejemplo.txt \
  --manzanas 15 \
  --bolsa 5 \
  --exportar-gif assets/simulacion.gif \
  --sin-ventana
```

### Reproducibilidad

Se puede fijar una semilla aleatoria para obtener siempre la misma
disposición de manzanas:

```bash
python main.py --mapa maps/mapa_ejemplo.txt --manzanas 15 --bolsa 5 --semilla 42
```

## Formato del mapa

El mapa debe estar contenido en un archivo de texto (`.txt`) con
estructura rectangular, utilizando la siguiente representación:

| Símbolo | Significado |
|---------|-------------|
| `#` | Muralla |
| Espacio en blanco | Nodo transitable |
| `S` | Punto de inicio |
| `E` | Punto de salida |

Ejemplo (`maps/mapa_ejemplo.txt`):

```
##########
#S       #
#  ####  #
#  #  #  #
#  #  #  #
#  ####  #
#        #
#  ####  #
#      E #
##########
```

## Pruebas

El proyecto incluye pruebas automatizadas con `pytest` para el parseo
del mapa, la construcción del grafo y el comportamiento del agente:

```bash
pytest
```

## Subir el proyecto a GitHub

Desde la raíz del proyecto (`wary-walker/`):

```bash
git init
git add .
git commit -m "Proyecto inicial: explorador DFS en entornos dinámicos"
git branch -M main
git remote add origin https://github.com/<tu-usuario>/wary-walker.git
git push -u origin main
```

Si ya creaste el repositorio en GitHub con un README o licencia
inicial, primero sincroniza antes de subir:

```bash
git pull origin main --allow-unrelated-histories
git push -u origin main
```

## Documentación adicional

- [`docs/ARQUITECTURA.md`](docs/ARQUITECTURA.md) — lógica del
  algoritmo, modelo de confianza y decisiones de diseño.
- [`docs/DECLARACION_USO_IA.md`](docs/DECLARACION_USO_IA.md) —
  declaración de uso de inteligencia artificial durante el desarrollo.

## Tecnologías utilizadas

- Python 3
- Matplotlib
- Pillow (exportación de animaciones a `.gif`)
- pytest

## Autor

**D. Martinez**
