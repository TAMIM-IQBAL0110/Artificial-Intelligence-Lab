from queue import PriorityQueue 

def bestFirstSearch(graph, source, goal, heuristic):
    visited = set()
    pq = PriorityQueue()  # Priority queue -> (h(n), node, path, cost)
    pq.put((heuristic[source], source, [source], 0))

    while not pq.empty():
        h, node, path, cost = pq.get()

        if node in visited:
            continue
        visited.add(node)

        if node == goal:
            return path, cost

        for child, edgeCost in graph.get(node, []):
            if child not in visited:
                pq.put((heuristic[child], child, path + [child], cost + edgeCost))

    return None, float('inf')


graph = {
    'A': [('B', 1), ('C', 3)],
    'B': [('A', 1), ('D', 3), ('E', 1)],
    'C': [('A', 3), ('F', 5)],
    'D': [('B', 3)],
    'E': [('B', 1), ('F', 2)],
    'F': [('C', 5), ('E', 2)]
}

heuristic = {
    'A': 7,
    'B': 6,
    'C': 2,
    'D': 1,
    'E': 3,
    'F': 0
}

# Run the search
path, cost = bestFirstSearch(graph, 'A', 'F', heuristic)
print("Path found:", path)
print("Total cost:", cost)
