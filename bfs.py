from collections import deque

def bfs(source, goal):
    visited[source] = True
    queue = deque([source])
    dist[source] = 0
    parent[source] = -1
    
    while queue:
        node = queue.popleft()
        if node == goal:
            break
        for child, cost in graph[node]:
            if not visited[child]:
                visited[child] = True
                dist[child] = dist[node] + cost
                parent[child] = node
                queue.append(child)

#graph vertex, edge,goal input
vertex, edge, goal = map(int, input().split())

visited = [False] * (vertex + 1)
parent = {}
dist = {}
graph = []
for i in  range(vertex+1):
    graph.append([]);

# graph input
for i in range(edge):
    u, v, w = map(int, input().split())
    graph[u].append((v, w))
    graph[v].append((u, w))

bfs(1, goal)

if not visited[goal]:
    print("There is no path found due to goal node is disconnected from source so path cost is infinity")
else:
    path = []
    cur = goal
    while cur != -1:
        path.append(cur)
        cur = parent[cur]
    path.reverse()
    print("cost:", dist[goal])
    print("path:", path)
# 8 7 7
# 1 3 3
# 1 2 4
# 2 4 3
# 2 6 9
# 6 7 2
# 3 5 9
# 5 8 11