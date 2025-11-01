def dfs(vertex,parent):
    visited[vertex] = True
    for child in graph[vertex]:
        if not visited[child]:
            if dfs(child,vertex):
                return True
        elif child!=parent:
            return True
    return False


vertex,edge = map(int,input().split())
visited = [False]*(vertex+1)
graph = []
for i in  range(vertex+1):
    graph.append([]);

for i in range(edge):
    u,v = map(int,input().split())
    graph[u].append(v)
    graph[v].append(u)

#check cycle
cycleDetected = False
for i in range(1,vertex+1):
    if not visited[i]:
        if dfs(i,0): 
            cycleDetected = True
            break

if cycleDetected:
    print("Cycle detected")
else:
    print("No cycle")

# 6 6
# 1 2 
# 1 4 
# 1 3 
# 3 5
# 3 6
# 5 6
