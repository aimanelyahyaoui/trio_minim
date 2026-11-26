def minTrioDegree(n: int, edges: list[list[int]]) -> int:
    """Retorna el grau mínim de tots els trios del graf, o -1 si no n'hi ha cap."""
    if len(edges) < 3 or n < 3:
        return -1

    adj = [[False] * (n + 1) for _ in range(n + 1)]
    deg = [0] * (n + 1)

    for u, v in edges:
        adj[u][v] = True
        adj[v][u] = True
        deg[u] += 1
        deg[v] += 1

    min_deg = float("inf")

    for i in range(1, n - 1):
        if deg[i] < 2:
            continue
        row_i = adj[i]
        deg_i = deg[i]
        for j in range(i + 1, n):
            if not row_i[j] or deg[j] < 2:
                continue
            # Qualsevol node k del trio té deg[k] >= 2, així que el grau del trio >= deg_i + deg[j] - 4
            if deg_i + deg[j] - 4 >= min_deg:
                continue
            row_j = adj[j]
            base = deg_i + deg[j] - 6
            for k in range(j + 1, n + 1):
                if row_i[k] and row_j[k]:
                    trio_deg = base + deg[k]
                    if trio_deg < min_deg:
                        min_deg = trio_deg
                        if min_deg == 0:
                            return 0

    return -1 if min_deg == float("inf") else int(min_deg)


if __name__ == "__main__":
    # Exemple 1
    assert minTrioDegree(6, [[1, 2], [1, 3], [2, 3], [1, 4], [2, 5], [3, 6], [4, 5], [5, 6]]) == 3
    # Exemple 2
    assert minTrioDegree(7, [[1, 2], [2, 3], [3, 1], [3, 4], [4, 5], [5, 6], [6, 4], [6, 7]]) == 1
    # Casos límit
    assert minTrioDegree(2, []) == -1
    assert minTrioDegree(4, [[1, 2], [2, 3], [3, 4]]) == -1
    assert minTrioDegree(4, [[3, 1], [2, 1], [3, 2]]) == 0
    assert minTrioDegree(5, [[1, 2], [2, 3], [1, 3], [4, 5]]) == 0
    print("Tots els tests han passat!")
