# Sistema Inteligente de Optimización de Rutas (Algoritmo de Dijkstra) 🗺️

![Python](https://img.shields.io/badge/Python-3.x-blue.svg)
![Dash](https://img.shields.io/badge/Dash-Plotly-brightgreen.svg)
![Estado](https://img.shields.io/badge/Estado-Completado-success.svg)

Este proyecto académico de Inteligencia Artificial consiste en un sistema cartográfico soberano y 100% offline para la **búsqueda de rutas topológicas óptimas** en el territorio peruano. A diferencia de las soluciones tradicionales basadas en APIs comerciales (Google Maps Platform, Mapbox), este motor renderiza el entorno geoespacial de manera estrictamente local y calcula trayectos matemáticamente precisos.

## 🧠 Arquitectura Lógica y Matemáticas

El núcleo del sistema no utiliza distancias euclidianas planas, sino trigonometría esférica avanzada para asegurar precisión en las predicciones.

### 1. Búsqueda Heurística: Algoritmo de Dijkstra
Se implementó el clásico **Algoritmo de Dijkstra** sustentado por una cola de prioridad (`heapq`). Este enfoque extrae eficientemente el nodo con el menor costo acumulado, garantizando encontrar matemáticamente el camino más corto (costo mínimo) entre cualquier par de ciudades en el grafo en un tiempo de $O(V \log V + E)$.

### 2. Geodesia: Fórmula del Haversine
Para determinar el peso de las aristas del grafo con total precisión, se emplea la **Fórmula del Haversine**. Este cálculo trigonométrico modela la curvatura volumétrica media de la Tierra ($R = 6371 \text{ km}$), permitiendo obtener la distancia exacta de círculo máximo entre dos puntos dadas sus coordenadas geográficas (latitud y longitud).

## 🚀 Características Técnicas Destacadas

*   **Soberanía de Datos (Offline)**: Todo el renderizado se efectúa localmente usando `plotly.graph_objects.Scattergeo` en un motor vectorial SVG/WebGL en el navegador, eliminando cualquier tipo de dependencia externa de red.
*   **Geometría Vectorial Direccional**: En lugar de utilizar imágenes estáticas, se programó una subrutina matemática (`puntos_flecha()`) que calcula los ángulos exactos y dibuja "puntas de flecha" dinámicas sobre los trayectos.
*   **UI/UX Premium (Glassmorphism)**: Interfaz de usuario diseñada con CSS moderno, presentando un panel translúcido con desglose kilométrico detallado tramo por tramo.
*   **Performance Inmediata**: Resoluciones complejas de enrutamiento procesadas en milisegundos gracias al bajo acoplamiento de la arquitectura de grafos en memoria.

## 🛠️ Stack Tecnológico

| Tecnología | Descripción |
| :--- | :--- |
| **Python 3** | Lenguaje núcleo del sistema. |
| **Dash (Plotly)** | Framework reactivo para la construcción de la Interfaz Gráfica (GUI). |
| **Plotly Scattergeo** | Motor de renderizado cartográfico y proyecciones geográficas locales. |
| **Vanilla CSS** | Estilizado moderno de los componentes, tipografías y contenedores. |

## 📦 Instalación y Ejecución

1. Clona el repositorio y asegúrate de tener Python instalado.
2. Instala las dependencias necesarias ejecutando:
   ```bash
   pip install dash plotly
   ```
3. Levanta el servidor local interactivo:
   ```bash
   python app.py
   ```
4. Abre tu navegador web y dirígete a: `http://127.0.0.1:8052`

## 🗂️ Estructura del Proyecto

```text
rutas/
├── app.py                  # Servidor Dash, interfaz GUI y renderizado del mapa
├── data/
│   └── capitales.py        # Grafo topológico: 25 ciudades, coordenadas (Lat/Lon) y conexiones
└── logic/
    ├── dijkstra.py         # Motor de búsqueda informada y prioridad
    └── haversine.py        # Cálculos trigonométricos de la curvatura terrestre
```

## 👨‍💻 Autor
*   **Joel Edwars Mallea Bustinza**
*   *Universidad Nacional del Altiplano - Ingeniería de Sistemas*
*   *Curso:* Inteligencia Artificial - 2026
