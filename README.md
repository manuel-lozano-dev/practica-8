# Práctica 8 — Caminos Mínimos: Dijkstra, Bellman-Ford y Floyd-Warshall

**Curso:** Diseño y Análisis de Algoritmos  
**Práctica:** 8  
**Profesor:** Aldana Saldaña Hector
**Alumno:** Rivera Murillo José Manuel
**Grupo:** 2507

---

## Estructura del repositorio

```
Practica8/
├── README.md
├── dijkstra.py
├── bellman_ford.py
├── floyd_warshall.py
├── experimentos.py
├── aplicacion_mexico.py
└── reporte.pdf
```

## Descripción

| Archivo | Contenido |
|---|---|
| `dijkstra.py` | Algoritmo de Dijkstra con min-heap, reconstrucción de caminos y grafos de prueba |
| `bellman_ford.py` | Bellman-Ford con detección de ciclos negativos y terminación anticipada |
| `floyd_warshall.py` | Floyd-Warshall con matriz de predecesores y detección de ciclos |
| `experimentos.py` | Comparación experimental Dijkstra vs Bellman-Ford vs Floyd-Warshall |
| `aplicacion_mexico.py` | Aplicaciones: rutas de paquetería, arbitraje financiero y red social |

## Ejecución

### Requisitos
```bash
pip install matplotlib
```

### Correr cada módulo

```bash
# Problema 1 — Dijkstra
python3 dijkstra.py

# Problema 2 — Bellman-Ford
python3 bellman_ford.py

# Problema 3 — Floyd-Warshall
python3 floyd_warshall.py

# Problema 4 — Experimentos comparativos (genera gráfica PNG)
python3 experimentos.py

# Problema 5 — Aplicaciones al contexto mexicano
python3 aplicacion_mexico.py
```

## Resultados principales

- **Dijkstra** (grafo sesión 4.3, desde A): E=1, F=9, D=8, C=2, B=4
- **Bellman-Ford** detecta dist(A→C) = **-1** con aristas de peso negativo
- **Bellman-Ford** retorna `None` ante ciclos negativos (A→B→C→A: peso -1)
- **Floyd-Warshall** calcula correctamente matrices APSP con pesos negativos
- **Experimentos**: Dijkstra hasta 11× más rápido que Bellman-Ford; Floyd-Warshall 6.5× más lento que Dijkstra×|V| en |V|=100
- **Aplicación**: CDMX→GDL vía QRO-LEN-GDL (526 km) es más corta que la ruta directa (541 km)

## Complejidades

| Algoritmo | Temporal | Espacial |
|---|---|---|
| Dijkstra | O(\|E\| log \|V\|) | O(\|V\|) |
| Bellman-Ford | O(\|V\| · \|E\|) | O(\|V\|) |
| Floyd-Warshall | O(\|V\|³) | O(\|V\|²) |

