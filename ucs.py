from queue import PriorityQueue 

def uniformCostSearch(graph, source, goal):
    pq = PriorityQueue()
    pq.put((0, source, [source]))  # (cost, node, path)
    visited = set()
    
    while not pq.empty():
        cost, node, path = pq.get()
        
        if node == goal:
            return cost, path
        
        if node in visited:
            continue
        visited.add(node)
        
        for child, weight in graph.get(node, []):
            if child not in visited:
                pq.put((cost + weight, child, path + [child]))
    
    return float("inf"), []

graph = {
    'A': [('B', 2), ('C', 5)],
    'B': [('C', 1), ('D', 4)],
    'C': [('D', 1)],
    'D': []
}

cost, path = uniformCostSearch(graph, 'A', 'D')

print("Least Cost Path:", path)
print("Total Cost:", cost)
