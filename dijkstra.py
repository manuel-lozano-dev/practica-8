"""
dijkstra.py
Implementación del algoritmo de Dijkstra para caminos mínimos
desde una fuente en grafos dirigidos con pesos no negativos.

Complejidad temporal: O(|E| log |V|) con min-heap binario
Complejidad espacial: O(|V| + |E|)

Práctica 8 - Diseño y Análisis de Algoritmos
"""

import heapq
import math
import random


# ══════════════════════════════════════════════════════════
#  Algoritmo de Dijkstra
# ══════════════════════════════════════════════════════════

def dijkstra(grafo, origen):
    """
    Encuentra los caminos mínimos desde el vértice origen hacia todos
    los demás vértices del grafo usando el algoritmo de Dijkstra.

    Requiere que todos los pesos de las aristas sean no negativos.

    Complejidad temporal: O(|E| log |V|)
    Complejidad espacial: O(|V|)

    Args:
        grafo (dict): {u: [(v, peso), ...]} representación por listas de adyacencia.
        origen: Vértice de inicio del recorrido.

    Returns:
        dist (dict): {v: distancia_mínima_desde_origen}
                     math.inf si el vértice no es alcanzable.
        prev (dict): {v: predecesor_en_el_camino_mínimo}
                     None si el vértice no es alcanzable o es el origen.
    """
    # Inicializar distancias a infinito y predecesor a None
    dist = {v: math.inf for v in grafo}
    prev = {v: None for v in grafo}
    dist[origen] = 0

    # Min-heap: (distancia_tentativa, vértice)
    heap = [(0, origen)]

    while heap:
        d_actual, u = heapq.heappop(heap)

        # Si la distancia en el heap ya está desactualizada, ignorar (lazy deletion)
        if d_actual > dist[u]:
            continue

        for v, peso in grafo.get(u, []):
            # Relajación de la arista (u, v)
            nueva_dist = dist[u] + peso
            if nueva_dist < dist[v]:
                dist[v] = nueva_dist
                prev[v] = u
                heapq.heappush(heap, (nueva_dist, v))

    return dist, prev


def reconstruir_camino(prev, origen, destino):
    """
    Reconstruye el camino mínimo desde origen hasta destino
    usando el diccionario de predecesores.

    Args:
        prev (dict): Diccionario de predecesores generado por dijkstra().
        origen: Vértice de inicio.
        destino: Vértice de destino.

    Returns:
        list: Secuencia de vértices del camino mínimo, o [] si no existe.
    """
    camino = []
    actual = destino
    while actual is not None:
        camino.append(actual)
        actual = prev.get(actual)
        if actual == origen:
            camino.append(origen)
            break
    if not camino or camino[-1] != origen:
        return []
    return camino[::-1]


# ══════════════════════════════════════════════════════════
#  Grafos de prueba
# ══════════════════════════════════════════════════════════

def grafo_sesion43():
    """
    Grafo de la sesión 4.3:
    A-B:4, A-C:2, A-E:1, B-D:5, B-E:1, C-D:6, C-F:7, D-E:2, D-F:8
    """
    return {
        'A': [('B', 4), ('C', 2), ('E', 1)],
        'B': [('D', 5), ('E', 1)],
        'C': [('D', 6), ('F', 7)],
        'D': [('E', 2), ('F', 8)],
        'E': [],
        'F': []
    }


def grafo_aleatorio_positivo(n=10, m=20, peso_max=20, semilla=99):
    """
    Genera un grafo dirigido aleatorio con pesos positivos.

    Args:
        n (int): Número de vértices (etiquetados 1..n).
        m (int): Número de aristas.
        peso_max (int): Peso máximo.
        semilla (int): Semilla para reproducibilidad.

    Returns:
        dict: Grafo como lista de adyacencia.
    """
    random.seed(semilla)
    vertices = list(range(1, n + 1))
    grafo = {v: [] for v in vertices}

    # Árbol generador para garantizar alcanzabilidad desde el vértice 1
    orden = vertices[:]
    random.shuffle(orden)
    for i in range(1, len(orden)):
        u, v = orden[i - 1], orden[i]
        w = random.randint(1, peso_max)
        grafo[u].append((v, w))

    # Aristas adicionales aleatorias
    extra = 0
    intentos = 0
    target = m - (n - 1)
    while extra < target and intentos < 2000:
        u = random.choice(vertices)
        v = random.choice(vertices)
        if u != v and not any(vecino == v for vecino, _ in grafo[u]):
            grafo[u].append((v, random.randint(1, peso_max)))
            extra += 1
        intentos += 1

    return grafo


# ══════════════════════════════════════════════════════════
#  Programa principal
# ══════════════════════════════════════════════════════════

def imprimir_resultados(nombre, grafo, origen, dist, prev):
    sep = "─" * 58
    print(f"\n{sep}")
    print(f"  DIJKSTRA — {nombre}")
    print(f"  Origen: {origen}")
    print(sep)
    print(f"  {'Destino':>8}  {'Distancia':>10}  Camino mínimo")
    print(f"  {'-------':>8}  {'----------':>10}  -------------")
    for v in sorted(dist, key=lambda x: str(x)):
        d = dist[v]
        if d == math.inf:
            print(f"  {str(v):>8}  {'∞':>10}  (no alcanzable)")
        else:
            camino = reconstruir_camino(prev, origen, v)
            ruta = " → ".join(str(x) for x in camino)
            print(f"  {str(v):>8}  {d:>10}  {ruta}")


if __name__ == "__main__":
    # ── Grafo sesión 4.3 ──────────────────────────────────
    g1 = grafo_sesion43()
    dist1, prev1 = dijkstra(g1, 'A')
    imprimir_resultados("Grafo Sesión 4.3 (6 vértices)", g1, 'A', dist1, prev1)

    # ── Grafo aleatorio ────────────────────────────────────
    g2 = grafo_aleatorio_positivo(10, 20, semilla=99)
    dist2, prev2 = dijkstra(g2, 1)
    imprimir_resultados("Grafo Aleatorio (10v, 20a)", g2, 1, dist2, prev2)
