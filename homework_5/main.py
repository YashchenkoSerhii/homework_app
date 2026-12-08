def dijkstra(graph, start):
    infinity = float("inf")
    distances = {vertex: infinity for vertex in graph}
    distances[start] = 0
    unvisited = set(graph)

    while unvisited:
        current = min(unvisited, key=distances.get)
        if distances[current] == infinity:
            break
        unvisited.remove(current)

        for neighbor, weight in graph[current].items():
            candidate_distance = distances[current] + weight
            if candidate_distance < distances[neighbor]:
                distances[neighbor] = candidate_distance

    return distances


if __name__ == "__main__":
    graph_weighted = {
        "A": {"B": 3, "C": 6, "D": 1},
        "B": {"A": 3, "E": 8},
        "C": {"A": 6, "D": 4, "E": 4},
        "D": {"A": 1, "C": 4, "E": 12},
        "E": {"B": 8, "C": 4, "D": 12},
    }
    start = "A"
    print(f"Найкоротші відстані: {dijkstra(graph_weighted, start)}")
