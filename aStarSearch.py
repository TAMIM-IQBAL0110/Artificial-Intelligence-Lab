from queue import PriorityQueue 

def aStarSearch(graph, source, goal, heuristic):
    pq = PriorityQueue()
    pq.put((heuristic[source], 0, source, [source]))  # (f, g, node, path)
    visited = set()

    while not pq.empty():
        f, g, node, path = pq.get()

        if node == goal:
            return g, path

        if node in visited:
            continue
        visited.add(node)

   
        for child, cost in graph.get(node, []):
            if child not in visited:
                new_g = g + cost
                new_f = new_g + heuristic[child]
                pq.put((new_f, new_g, child, path + [child]))

    return float("inf"), []  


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
    'E': 0,
    'F': 3
}

cost, path = aStarSearch(graph, 'A', 'E', heuristic)

print("Shortest path:", path)
print("Total cost:", cost)
