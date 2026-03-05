# Visualizador del Algoritmo A* para Navegación Autónoma

## Descripción

Este proyecto implementa el algoritmo de búsqueda **A*** (A Star) para encontrar la ruta más corta entre dos puntos dentro de una cuadrícula que simula un mapa urbano.

La aplicación permite visualizar cómo el algoritmo explora diferentes nodos hasta encontrar el camino óptimo evitando obstáculos. Para ello se ha desarrollado una interfaz gráfica interactiva utilizando **Python y la librería Pygame**.

El objetivo del proyecto es comprender el funcionamiento de los algoritmos de búsqueda utilizados en inteligencia artificial y aplicarlos en un entorno visual.

---

## Características

- Visualización del algoritmo **A*** paso a paso.
- Representación de un **mapa en cuadrícula**.
- Colocación interactiva de:
  - Punto de inicio.
  - Punto de destino.
  - Obstáculos.
- Exploración de nodos durante la búsqueda.
- Cálculo de la **ruta más corta**.
- Animación de un vehículo recorriendo el camino encontrado.
- Interfaz gráfica clara con panel de instrucciones.

---

## Tecnologías utilizadas

- Python.
- Pygame.
- Algoritmo A* (A Star Pathfinding).

---

## Instalación

1. Clonar o descargar el repositorio.

2. Instalar las dependencias:

    pip install -r requirements.txt

3. Ejecutar el programa:

    python main.py


---

## Controles

**Click Izquierdo**  
Colocar inicio, destino y obstáculos.

**Click Derecho**  
Borrar casilla.

**ESPACIO**  
Ejecutar el algoritmo A*.

**C**  
Limpiar el mapa.

---

## Funcionamiento del algoritmo A*

El algoritmo A* es un algoritmo de búsqueda que encuentra el camino más corto entre dos nodos combinando:

- **g(n)** → coste desde el nodo inicial hasta el nodo actual  
- **h(n)** → estimación heurística del coste hasta el destino  

La función utilizada es:

    f(n) = g(n) + h(n)


En este proyecto se utiliza una **heurística basada en distancia euclidiana** para estimar la distancia entre nodos.

---

## Aplicaciones del algoritmo A*

El algoritmo A* se utiliza en numerosos ámbitos:

- Sistemas de navegación GPS.
- Videojuegos.
- Robots autónomos.
- Vehículos autónomos.
- Planificación de rutas en inteligencia artificial.

---

## Autora

**Isabel Curado España**  