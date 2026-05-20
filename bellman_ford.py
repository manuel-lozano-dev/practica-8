"""
bellman_ford.py
Implementación del algoritmo de Bellman-Ford para caminos mínimos
en grafos dirigidos con pesos negativos y detección de ciclos negativos.

Complejidad temporal: O(|V| · |E|)
Complejidad espacial: O(|V|)

Práctica 8 - Diseño y Análisis de Algoritmos
"""

import math


# ══════════════════════════════════════════════════════════
#  Algoritmo de Bellman-Ford
# ══════════════════════════════════════════════════════════

def bellman_ford(grafo, origen):
    """
    Encuentra los caminos mínimos desde el vértice origen usando
    el algoritmo de Bellman-Ford. Soporta pesos negativos y detecta
    ciclos negativos alcanzables desde el origen.

    Algoritmo:
      1. Inicializar dist[origen] = 0, dist[v] = ∞ para el resto.
      2. Relajar todas las aristas |V| - 1 veces.
      3. Una iteración adicional: si alguna arista aún se puede relajar,
         existe un ciclo negativo alcanzable.

    Complejidad temporal: O(|V| · |E|)
    Complejidad espacial: O(|V|)

    Args:
        grafo (dict): {u: [(v, peso), ...]} lista de adyacencia.
        origen: Vértice de inicio.

    Returns:
        dist (dict | None): Distancias mínimas, o None si hay ciclo negativo.
        prev (dict | None): Predecesores en el camino mínimo, o None.
    """
    vertices = list(grafo.keys())
    n = len(vertices)

    # Extraer lista plana de aristas para iterar eficientemente
    aristas = []
    for u in grafo:
        for v, peso in grafo[u]:
            aristas.append((u, v, peso))

    # Inicialización
    dist = {v: math.inf for v in vertices}
    prev = {v: None for v in vertices}
    dist[origen] = 0

    # Paso 1: Relajar |V| - 1 veces
    for _ in range(n - 1):
        actualizado = False
        for u, v, peso in aristas:
            if dist[u] != math.inf and dist[u] + peso < dist[v]:
                dist[v] = dist[u] + peso
                prev[v] = u
                actualizado = True
        # Optimización: terminar temprano si no hubo actualizaciones
        if not actualizado:
            break

    # Paso 2: Detección de ciclos negativos
    for u, v, peso in aristas:
        if dist[u] != math.inf and dist[u] + peso < dist[v]:
            # Ciclo negativo alcanzable desde el origen
            return None, None

    return dist, prev


def reconstruir_camino(prev, origen, destino):
    """
    Reconstruye el camino mínimo desde origen hasta destino.

    Args:
        prev (dict): Diccionario de predecesores.
        origen: Vértice de inicio.
        destino: Vértice de destino.

    Returns:
        list: Secuencia de vértices del camino mínimo, o [] si no existe.
    """
    camino = []
    actual = destino
    visitados = set()
    while actual is not None:
        if actual in visitados:
            return []  # ciclo detectado en reconstrucción
        visitados.add(actual)
        camino.append(actual)
        if actual == origen:
            break
        actual = prev.get(actual)
    if not camino or camino[-1] != origen:
        return []
    return camino[::-1]


# ══════════════════════════════════════════════════════════
#  Grafos de prueba
# ══════════════════════════════════════════════════════════

def grafo_sesion43():
    """Mismo grafo de la sesión 4.3 para verificar coincidencia con Dijkstra."""
    return {
        'A': [('B', 4), ('C', 2), ('E', 1)],
        'B': [('D', 5), ('E', 1)],
        'C': [('D', 6), ('F', 7)],
        'D': [('E', 2), ('F', 8)],
        'E': [],
        'F': []
    }


def grafo_pesos_negativos():
    """
    Grafo con pesos negativos pero sin ciclos negativos.
    A→B:1, B→C:-2, A→C:5
    Distancia A→C = -1 (por A→B→C)
    """
    return {
        'A': [('B', 1), ('C', 5)],
        'B': [('C', -2)],
        'C': []
    }


def grafo_ciclo_negativo():
    """
    Grafo con ciclo negativo: A→B:1, B→C:-3, C→A:1
    Ciclo A→B→C→A con peso 1 + (-3) + 1 = -1 (negativo).
    """
    return {
        'A': [('B', 1)],
        'B': [('C', -3)],
        'C': [('A', 1), ('D', 2)],
        'D': []
    }


def grafo_negativo_sin_ciclo():
    """
    Grafo más complejo con pesos negativos pero sin ciclo negativo.
    Útil para demostrar que Bellman-Ford funciona donde Dijkstra falla.
    """
    return {
        'S': [('A', 6), ('B', 7)],
        'A': [('C', 5), ('D', -4)],
        'B': [('A', 8), ('D', 9)],  # B→A: -2 → ciclo? No, B→A:8 positivo
        'C': [('B', -2)],
        'D': [('S', 2)],
    }


# ══════════════════════════════════════════════════════════
#  Programa principal
# ══════════════════════════════════════════════════════════

def imprimir_resultados(nombre, origen, dist, prev):
    sep = "─" * 58
    print(f"\n{sep}")
    print(f"  BELLMAN-FORD — {nombre}")
    print(f"  Origen: {origen}")
    print(sep)
    if dist is None:
        print("  ⚠ CICLO NEGATIVO DETECTADO — distancias no definidas")
        return
    print(f"  {'Destino':>8}  {'Distancia':>10}  Camino mínimo")
    print(f"  {'-------':>8}  {'----------':>10}  -------------")
    for v in sorted(dist, key=lambda x: str(x)):
        d = dist[v]
        if d == math.inf:
            print(f"  {str(v):>8}  {'∞':>10}  (no alcanzable)")
        else:
            camino = reconstruir_camino(prev, origen, v)
            ruta = " → ".join(str(x) for x in camino) if camino else str(v)
            print(f"  {str(v):>8}  {d:>10}  {ruta}")


if __name__ == "__main__":
    # ── Grafo sesión 4.3 (sin pesos negativos) ────────────
    g1 = grafo_sesion43()
    dist1, prev1 = bellman_ford(g1, 'A')
    imprimir_resultados("Sesión 4.3 — verificar vs Dijkstra", 'A', dist1, prev1)

    # ── Grafo con pesos negativos (sin ciclo) ─────────────
    g2 = grafo_pesos_negativos()
    dist2, prev2 = bellman_ford(g2, 'A')
    imprimir_resultados("Pesos negativos sin ciclo negativo", 'A', dist2, prev2)

    # ── Grafo con ciclo negativo ───────────────────────────
    g3 = grafo_ciclo_negativo()
    dist3, prev3 = bellman_ford(g3, 'A')
    imprimir_resultados("Con ciclo negativo A→B→C→A", 'A', dist3, prev3)

    # ── Grafo negativo sin ciclo (más complejo) ────────────
    g4 = grafo_negativo_sin_ciclo()
    dist4, prev4 = bellman_ford(g4, 'S')
    imprimir_resultados("Negativo sin ciclo (CLRS ejemplo)", 'S', dist4, prev4)
