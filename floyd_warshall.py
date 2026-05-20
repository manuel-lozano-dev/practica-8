"""
floyd_warshall.py
Implementación del algoritmo de Floyd-Warshall para encontrar
caminos mínimos entre todos los pares de vértices (APSP).

Complejidad temporal: O(|V|³)
Complejidad espacial: O(|V|²)

Práctica 8 - Diseño y Análisis de Algoritmos
"""

import math


# ══════════════════════════════════════════════════════════
#  Algoritmo de Floyd-Warshall
# ══════════════════════════════════════════════════════════

def floyd_warshall(aristas, n):
    """
    Encuentra los caminos mínimos entre todos los pares de vértices
    usando el algoritmo de Floyd-Warshall (programación dinámica).

    Recurrencia: d[i][j] = min(d[i][j], d[i][k] + d[k][j])
    para k = 0, 1, ..., n-1

    Los vértices deben estar etiquetados como enteros 0..n-1.

    Complejidad temporal: O(|V|³)
    Complejidad espacial: O(|V|²)

    Args:
        aristas (list): Lista de tuplas (u, v, peso) con u,v en 0..n-1.
        n (int): Número de vértices.

    Returns:
        dist (list[list] | None): Matriz n×n de distancias mínimas,
                                   o None si se detecta ciclo negativo.
        siguiente (list[list]): Matriz n×n de "siguiente vértice" en el
                                 camino mínimo (para reconstrucción).
    """
    # Inicialización: distancias = ∞, diagonal = 0
    INF = math.inf
    dist = [[INF] * n for _ in range(n)]
    siguiente = [[None] * n for _ in range(n)]

    for i in range(n):
        dist[i][i] = 0

    for u, v, peso in aristas:
        if peso < dist[u][v]:   # Tomar el menor si hay aristas paralelas
            dist[u][v] = peso
            siguiente[u][v] = v

    # Triple bucle de programación dinámica
    for k in range(n):
        for i in range(n):
            for j in range(n):
                if dist[i][k] != INF and dist[k][j] != INF:
                    nueva = dist[i][k] + dist[k][j]
                    if nueva < dist[i][j]:
                        dist[i][j] = nueva
                        siguiente[i][j] = siguiente[i][k]

    # Detección de ciclos negativos: si d[i][i] < 0 para algún i
    for i in range(n):
        if dist[i][i] < 0:
            return None, None

    return dist, siguiente


def reconstruir_camino(siguiente, u, v):
    """
    Reconstruye el camino mínimo de u a v usando la matriz siguiente.

    Args:
        siguiente (list[list]): Matriz de siguiente vértice.
        u (int): Vértice origen.
        v (int): Vértice destino.

    Returns:
        list: Secuencia de vértices del camino, o [] si no existe.
    """
    if siguiente[u][v] is None:
        return []
    camino = [u]
    actual = u
    while actual != v:
        actual = siguiente[actual][v]
        camino.append(actual)
        if len(camino) > len(siguiente):  # Protección ante ciclos
            return []
    return camino


def imprimir_matriz(dist, n, etiquetas=None):
    """Imprime la matriz de distancias de forma legible."""
    if etiquetas is None:
        etiquetas = [str(i) for i in range(n)]
    INF = math.inf

    ancho = max(len(e) for e in etiquetas) + 2
    encabezado = " " * (ancho + 2) + "  ".join(f"{e:>{ancho}}" for e in etiquetas)
    print(encabezado)
    print(" " * (ancho + 2) + "-" * (len(encabezado) - ancho - 2))
    for i in range(n):
        fila = f"{etiquetas[i]:>{ancho}} |"
        for j in range(n):
            d = dist[i][j]
            celda = "∞" if d == INF else str(int(d) if d == int(d) else d)
            fila += f"  {celda:>{ancho}}"
        print(fila)


# ══════════════════════════════════════════════════════════
#  Grafos de prueba
# ══════════════════════════════════════════════════════════

def grafo_k4_ponderado():
    """
    K4 dirigido ponderado (vértices 0,1,2,3).
    Aristas dirigidas con diferentes pesos.
    """
    return [
        (0, 1, 3), (0, 2, 8), (0, 3, -4),
        (1, 3, 7), (1, 2, 4),
        (2, 0, 2),
        (3, 2, 6), (3, 0, 0),
    ], 4, ['0','1','2','3']


def grafo_pesos_negativos_sin_ciclo():
    """
    Grafo con pesos negativos pero sin ciclo negativo (4 vértices).
    """
    return [
        (0, 1, 1), (0, 2, 5),
        (1, 2, -2),
        (2, 3, 3),
        (3, 1, 2),
    ], 4, ['A','B','C','D']


def grafo_ciclo_negativo():
    """
    Grafo con ciclo negativo: 0→1:1, 1→2:-3, 2→0:1
    Ciclo 0→1→2→0: 1-3+1 = -1 (negativo).
    """
    return [
        (0, 1, 1),
        (1, 2, -3),
        (2, 0, 1),
        (2, 3, 2),
    ], 4, ['A','B','C','D']


# ══════════════════════════════════════════════════════════
#  Programa principal
# ══════════════════════════════════════════════════════════

if __name__ == "__main__":
    sep = "═" * 58

    # ── K4 ponderado ──────────────────────────────────────
    aristas, n, etiquetas = grafo_k4_ponderado()
    print(f"\n{sep}")
    print("  FLOYD-WARSHALL — K4 ponderado (CLRS §25.2)")
    print(sep)
    dist, sig = floyd_warshall(aristas, n)
    if dist is None:
        print("  ⚠ CICLO NEGATIVO DETECTADO")
    else:
        print("  Matriz de distancias mínimas:")
        imprimir_matriz(dist, n, etiquetas)
        print("\n  Algunos caminos mínimos:")
        pares = [(0,1),(0,2),(0,3),(1,0),(2,0),(3,0),(1,3),(2,1)]
        for u, v in pares:
            camino = reconstruir_camino(sig, u, v)
            ruta = " → ".join(etiquetas[x] for x in camino) if camino else "no existe"
            print(f"    {etiquetas[u]} → {etiquetas[v]}: dist={dist[u][v]:.0f}  camino: {ruta}")

    # ── Pesos negativos sin ciclo ─────────────────────────
    aristas2, n2, etiq2 = grafo_pesos_negativos_sin_ciclo()
    print(f"\n{sep}")
    print("  FLOYD-WARSHALL — Pesos negativos sin ciclo negativo")
    print(sep)
    dist2, sig2 = floyd_warshall(aristas2, n2)
    if dist2 is None:
        print("  ⚠ CICLO NEGATIVO DETECTADO")
    else:
        print("  Matriz de distancias mínimas:")
        imprimir_matriz(dist2, n2, etiq2)

    # ── Ciclo negativo ────────────────────────────────────
    aristas3, n3, etiq3 = grafo_ciclo_negativo()
    print(f"\n{sep}")
    print("  FLOYD-WARSHALL — Grafo con ciclo negativo")
    print(sep)
    dist3, sig3 = floyd_warshall(aristas3, n3)
    if dist3 is None:
        print("  ⚠ CICLO NEGATIVO DETECTADO — distancias no definidas")
    else:
        print("  (Sin ciclo negativo detectado)")
        imprimir_matriz(dist3, n3, etiq3)
