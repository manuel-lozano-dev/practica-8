"""
aplicacion_mexico.py
Aplicación de los algoritmos de caminos mínimos a problemas del contexto mexicano:
  1. Rutas de paquetería entre ciudades de México (Dijkstra)
  2. Detección de arbitraje financiero MXN/USD/EUR/CAD (Bellman-Ford)
  3. Grados de separación en red social (Floyd-Warshall)

Práctica 8 - Diseño y Análisis de Algoritmos
"""

import math
from dijkstra import dijkstra, reconstruir_camino as dijkstra_camino
from bellman_ford import bellman_ford, reconstruir_camino as bf_camino
from floyd_warshall import floyd_warshall, reconstruir_camino as fw_camino, imprimir_matriz

# ══════════════════════════════════════════════════════════
#  1. RUTAS DE PAQUETERÍA — Dijkstra
# ══════════════════════════════════════════════════════════

def rutas_paqueteria():
    """
    Modela 6 ciudades mexicanas con distancias en km (rutas carreteras).
    Ciudades: CDMX, GDL (Guadalajara), MTY (Monterrey),
              PUE (Puebla), QRO (Querétaro), LEN (León)
    """
    print("\n" + "═" * 62)
    print("  APLICACIÓN 1: Rutas de Paquetería (Dijkstra)")
    print("  Ciudades mexicanas — distancias en km")
    print("═" * 62)

    grafo = {
        'CDMX': [('PUE', 135),  ('QRO', 222),  ('GDL', 541)],
        'PUE':  [('CDMX', 135), ('GDL', 680),  ('MTY', 1155)],
        'QRO':  [('CDMX', 222), ('GDL', 310),  ('LEN', 110),  ('MTY', 640)],
        'GDL':  [('CDMX', 541), ('QRO', 310),  ('LEN', 194),  ('MTY', 698)],
        'LEN':  [('QRO', 110),  ('GDL', 194),  ('MTY', 604)],
        'MTY':  [('QRO', 640),  ('GDL', 698),  ('LEN', 604),  ('PUE', 1155)],
    }

    origen = 'CDMX'
    dist, prev = dijkstra(grafo, origen)

    print(f"\n  Rutas mínimas desde {origen}:\n")
    print(f"  {'Ciudad':>8}  {'Km':>7}  Ruta óptima")
    print(f"  {'------':>8}  {'---':>7}  -----------")
    for ciudad in ['PUE', 'QRO', 'GDL', 'LEN', 'MTY']:
        d = dist[ciudad]
        camino = dijkstra_camino(prev, origen, ciudad)
        ruta = " → ".join(camino)
        print(f"  {ciudad:>8}  {d:>7.0f}  {ruta}")

    return dist


# ══════════════════════════════════════════════════════════
#  2. ARBITRAJE FINANCIERO — Bellman-Ford
# ══════════════════════════════════════════════════════════

def arbitraje_financiero():
    """
    Detección de oportunidades de arbitraje entre divisas.

    Técnica: Los pesos de las aristas son -log(tipo_de_cambio).
    Un ciclo negativo en este grafo indica arbitraje: el producto de
    los tipos de cambio del ciclo > 1 (ganancia acumulada).

    Divisas: MXN, USD, EUR, CAD, JPY
    """
    print("\n" + "═" * 62)
    print("  APLICACIÓN 2: Arbitraje Financiero (Bellman-Ford)")
    print("  Divisas: MXN, USD, EUR, CAD, JPY")
    print("═" * 62)

    import math

    # Tipos de cambio aproximados (Mayo 2026)
    tipos_cambio = {
        ('MXN', 'USD'): 0.0508,   # 1 MXN = 0.0508 USD
        ('USD', 'MXN'): 19.69,
        ('USD', 'EUR'): 0.922,
        ('EUR', 'USD'): 1.085,
        ('EUR', 'CAD'): 1.558,
        ('CAD', 'EUR'): 0.642,
        ('MXN', 'EUR'): 0.0469,
        ('EUR', 'MXN'): 21.33,
        ('USD', 'CAD'): 1.430,
        ('CAD', 'USD'): 0.699,
        ('USD', 'JPY'): 149.2,
        ('JPY', 'USD'): 0.006702,
        ('MXN', 'CAD'): 0.0727,
        ('CAD', 'MXN'): 13.76,
    }

    # Escenario sin arbitraje (tasas reales de mercado)
    divisas = ['MXN', 'USD', 'EUR', 'CAD', 'JPY']
    grafo_sin_arb = {d: [] for d in divisas}
    for (origen, destino), tasa in tipos_cambio.items():
        peso = -math.log(tasa)
        grafo_sin_arb[origen].append((destino, peso))

    print("\n  [Escenario 1] Tipos de cambio de mercado (sin arbitraje)")
    dist_sa, prev_sa = bellman_ford(grafo_sin_arb, 'MXN')
    if dist_sa is None:
        print("  ⚠ ARBITRAJE DETECTADO en tasas de mercado")
    else:
        print("  ✓ Sin oportunidad de arbitraje")

    # Escenario con arbitraje (tasa EUR→CAD artificialmente alta)
    tipos_arb = dict(tipos_cambio)
    tipos_arb[('EUR', 'CAD')] = 1.62  # Inflada artificialmente

    grafo_con_arb = {d: [] for d in divisas}
    for (origen, destino), tasa in tipos_arb.items():
        peso = -math.log(tasa)
        grafo_con_arb[origen].append((destino, peso))

    print("\n  [Escenario 2] Con tasa EUR→CAD inflada artificialmente (1.62)")
    dist_ca, prev_ca = bellman_ford(grafo_con_arb, 'MXN')
    if dist_ca is None:
        print("  ⚠ ARBITRAJE DETECTADO: ciclo negativo en grafo de divisas")
        print("    Esto indica una oportunidad de ganancia sin riesgo.")
    else:
        print("  ✓ Sin oportunidad de arbitraje")

    return dist_sa


# ══════════════════════════════════════════════════════════
#  3. RED SOCIAL — Floyd-Warshall
# ══════════════════════════════════════════════════════════

def red_social():
    """
    Grados de separación en una red social pequeña de 8 usuarios.
    Las aristas son no dirigidas (representadas como dirigidas bidireccionalmente).
    Un peso de 1 en cada arista representa una conexión directa.
    """
    print("\n" + "═" * 62)
    print("  APLICACIÓN 3: Red Social — Grados de Separación")
    print("  (Floyd-Warshall sobre red no dirigida)")
    print("═" * 62)

    # Usuarios: 0=Ana, 1=Luis, 2=María, 3=Carlos, 4=Sofia,
    #           5=Jorge, 6=Valeria, 7=Diego
    usuarios = ['Ana', 'Luis', 'María', 'Carlos', 'Sofia',
                'Jorge', 'Valeria', 'Diego']
    n = len(usuarios)

    # Conexiones en la red social (pares de amigos)
    amistades = [
        (0, 1), (0, 2), (1, 3), (1, 4),
        (2, 4), (2, 5), (3, 6), (4, 5),
        (5, 7), (6, 7), (3, 7),
    ]

    # Convertir a aristas dirigidas bidireccionalmente (peso=1)
    aristas = []
    for u, v in amistades:
        aristas.append((u, v, 1))
        aristas.append((v, u, 1))

    dist, sig = floyd_warshall(aristas, n)

    if dist is None:
        print("  ⚠ Error inesperado")
        return

    print(f"\n  Matriz de grados de separación ({n} usuarios):\n")
    imprimir_matriz(dist, n, [u[:3] for u in usuarios])

    print("\n  Conexiones más distantes:")
    max_dist = 0
    par_max = (0, 0)
    for i in range(n):
        for j in range(n):
            if i != j and dist[i][j] != math.inf and dist[i][j] > max_dist:
                max_dist = dist[i][j]
                par_max = (i, j)

    i, j = par_max
    camino = fw_camino(sig, i, j)
    ruta = " → ".join(usuarios[x] for x in camino)
    print(f"    {usuarios[i]} ↔ {usuarios[j]}: {int(max_dist)} grados")
    print(f"    Ruta: {ruta}")

    # Calcular grado promedio de separación
    total = 0
    pares = 0
    for i in range(n):
        for j in range(n):
            if i != j and dist[i][j] != math.inf:
                total += dist[i][j]
                pares += 1
    promedio = total / pares if pares > 0 else 0
    print(f"\n  Grado promedio de separación: {promedio:.2f}")

    return dist


# ══════════════════════════════════════════════════════════
#  Entry point
# ══════════════════════════════════════════════════════════

if __name__ == "__main__":
    rutas_paqueteria()
    arbitraje_financiero()
    red_social()
    print("\n  Aplicaciones finalizadas con éxito.\n")
