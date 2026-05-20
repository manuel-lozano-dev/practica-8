"""
experimentos.py
Comparación experimental del rendimiento de Dijkstra, Bellman-Ford
y Floyd-Warshall en grafos de diferentes tamaños y densidades.

Práctica 8 - Diseño y Análisis de Algoritmos
"""

import time
import math
import random
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.ticker as ticker

from dijkstra import dijkstra
from bellman_ford import bellman_ford
from floyd_warshall import floyd_warshall


# ══════════════════════════════════════════════════════════
#  Generadores de grafos
# ══════════════════════════════════════════════════════════

def generar_grafo_dirigido(n, m_target, peso_min=1, peso_max=20, semilla=42):
    """Genera un grafo dirigido con pesos positivos."""
    random.seed(semilla)
    vertices = list(range(1, n + 1))
    grafo = {v: [] for v in vertices}

    # Árbol de alcanzabilidad
    orden = vertices[:]
    random.shuffle(orden)
    for i in range(1, len(orden)):
        u, v = orden[i-1], orden[i]
        grafo[u].append((v, random.randint(peso_min, peso_max)))

    # Aristas extra
    extra, intentos = 0, 0
    target = max(0, m_target - (n - 1))
    while extra < target and intentos < m_target * 10:
        u = random.choice(vertices)
        v = random.choice(vertices)
        if u != v and not any(w == v for w, _ in grafo[u]):
            grafo[u].append((v, random.randint(peso_min, peso_max)))
            extra += 1
        intentos += 1
    return grafo


def grafo_a_aristas_fw(grafo_dict):
    """Convierte lista de adyacencia a lista de aristas para Floyd-Warshall."""
    vertices = sorted(grafo_dict.keys())
    idx = {v: i for i, v in enumerate(vertices)}
    n = len(vertices)
    aristas = []
    for u in grafo_dict:
        for v, p in grafo_dict[u]:
            aristas.append((idx[u], idx[v], p))
    return aristas, n


def calcular_aristas(n, densidad):
    if densidad == "disperso":
        return max(n-1, n)
    elif densidad == "medio":
        return max(n-1, int(n * math.log2(n)))
    elif densidad == "denso":
        return min(n*(n-1), n*n//4)


# ══════════════════════════════════════════════════════════
#  Medición de tiempos
# ══════════════════════════════════════════════════════════

def medir(func, *args, reps=3):
    tiempos = []
    for _ in range(reps):
        t0 = time.perf_counter()
        func(*args)
        tiempos.append(time.perf_counter() - t0)
    return sum(tiempos) / len(tiempos)


# ══════════════════════════════════════════════════════════
#  Experimento 1: Dijkstra vs Bellman-Ford
# ══════════════════════════════════════════════════════════

def exp_dijkstra_vs_bellman(densidad="medio"):
    """Compara Dijkstra y Bellman-Ford en grafos medianos."""
    tamanos = [50, 100, 200, 500]
    res = {"n": [], "aristas": [], "dijkstra": [], "bellman": []}

    print(f"\n{'='*66}")
    print(f"  Dijkstra vs Bellman-Ford — densidad: {densidad}")
    print(f"{'='*66}")
    print(f"  {'n':>6} | {'|E|':>8} | {'Dijkstra (ms)':>14} | {'Bellman-Ford (ms)':>17}")
    print(f"  {'-'*6}-+-{'-'*8}-+-{'-'*14}-+-{'-'*17}")

    for n in tamanos:
        m = calcular_aristas(n, densidad)
        g = generar_grafo_dirigido(n, m)
        aristas_fw, n_fw = grafo_a_aristas_fw(g)
        e_real = sum(len(v) for v in g.values())
        origen = list(g.keys())[0]

        t_d = medir(dijkstra, g, origen) * 1000
        t_b = medir(bellman_ford, g, origen) * 1000

        res["n"].append(n)
        res["aristas"].append(e_real)
        res["dijkstra"].append(t_d)
        res["bellman"].append(t_b)

        print(f"  {n:>6} | {e_real:>8} | {t_d:>14.3f} | {t_b:>17.3f}")

    return res


# ══════════════════════════════════════════════════════════
#  Experimento 2: Floyd-Warshall en grafos pequeños
# ══════════════════════════════════════════════════════════

def exp_floyd_warshall():
    """Floyd-Warshall en grafos pequeños/medianos."""
    tamanos = [10, 20, 50, 100]
    res = {"n": [], "aristas": [], "floyd": [], "dijkstra_all": []}

    print(f"\n{'='*66}")
    print(f"  Floyd-Warshall vs Dijkstra×|V| (APSP)")
    print(f"{'='*66}")
    print(f"  {'n':>5} | {'|E|':>8} | {'Floyd-W (ms)':>13} | {'Dijkstra×n (ms)':>15} | Factor")
    print(f"  {'-'*5}-+-{'-'*8}-+-{'-'*13}-+-{'-'*15}-+-{'-'*6}")

    for n in tamanos:
        m = calcular_aristas(n, "medio")
        g = generar_grafo_dirigido(n, m)
        aristas_fw, n_fw = grafo_a_aristas_fw(g)
        e_real = sum(len(v) for v in g.values())

        t_fw = medir(floyd_warshall, aristas_fw, n_fw) * 1000

        # Dijkstra desde cada vértice
        vertices = list(g.keys())
        def dijkstra_all():
            for v in vertices:
                dijkstra(g, v)
        t_da = medir(dijkstra_all) * 1000

        factor = t_fw / t_da if t_da > 0 else float('inf')

        res["n"].append(n)
        res["aristas"].append(e_real)
        res["floyd"].append(t_fw)
        res["dijkstra_all"].append(t_da)

        print(f"  {n:>5} | {e_real:>8} | {t_fw:>13.3f} | {t_da:>15.3f} | {factor:>5.1f}×")

    return res


# ══════════════════════════════════════════════════════════
#  Visualización
# ══════════════════════════════════════════════════════════

def graficar(res_db, res_fw, ruta="experimentos_resultados.png"):
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 5))
    fig.suptitle("Comparación Experimental: Algoritmos de Caminos Mínimos",
                 fontsize=13, fontweight="bold")

    # Gráfica 1: Dijkstra vs Bellman-Ford
    ax1.plot(res_db["n"], res_db["dijkstra"], "o-", color="#1565C0",
             label="Dijkstra", linewidth=2, markersize=7)
    ax1.plot(res_db["n"], res_db["bellman"], "s--", color="#C62828",
             label="Bellman-Ford", linewidth=2, markersize=7)
    ax1.set_title("Dijkstra vs Bellman-Ford\n(densidad media)", fontsize=10)
    ax1.set_xlabel("Número de vértices |V|", fontsize=9)
    ax1.set_ylabel("Tiempo (ms)", fontsize=9)
    ax1.legend(fontsize=9)
    ax1.grid(True, linestyle="--", alpha=0.5)
    ax1.xaxis.set_major_locator(ticker.FixedLocator(res_db["n"]))

    # Gráfica 2: Floyd-Warshall vs Dijkstra×n
    ax2.plot(res_fw["n"], res_fw["floyd"], "o-", color="#2E7D32",
             label="Floyd-Warshall", linewidth=2, markersize=7)
    ax2.plot(res_fw["n"], res_fw["dijkstra_all"], "s--", color="#F57F17",
             label="Dijkstra × |V|", linewidth=2, markersize=7)
    ax2.set_title("Floyd-Warshall vs Dijkstra×|V|\n(APSP — densidad media)", fontsize=10)
    ax2.set_xlabel("Número de vértices |V|", fontsize=9)
    ax2.set_ylabel("Tiempo (ms)", fontsize=9)
    ax2.legend(fontsize=9)
    ax2.grid(True, linestyle="--", alpha=0.5)
    ax2.xaxis.set_major_locator(ticker.FixedLocator(res_fw["n"]))

    plt.tight_layout()
    plt.savefig(ruta, dpi=150, bbox_inches="tight")
    print(f"\n  Gráfica guardada en: {ruta}")
    return ruta


# ══════════════════════════════════════════════════════════
#  Entry point
# ══════════════════════════════════════════════════════════

if __name__ == "__main__":
    res_db = exp_dijkstra_vs_bellman("medio")
    res_fw = exp_floyd_warshall()
    graficar(res_db, res_fw,
             ruta="/home/claude/Practica8/experimentos_resultados.png")
    print("\n  Experimento finalizado con éxito.\n")
